#!/usr/bin/env python3
"""GND adalarını birleştirmek için sinyal izini kısa telle köprüleme.
gndkopru.py KLASOR [en_uzun_mm]
İki GND kaplama adasının ikisine de komşu olan (başka ağ) alt yüz iz parçalarını bulur; parçayı silip
iki ucuna geçiş deliği + üstten düz tel koyar (tel kurallarına uyarsa), kaplamayı yeniden döker,
ada sayısı azalıyorsa tutar. Ada sayısı azalmayana dek tekrarlar.
"""
import sys, os, math, json, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, islem
from geo import seg_poly, seg_pt, seg_seg, point_in_poly
MM = pcbnew.FromMM; TM = pcbnew.ToMM
d = sys.argv[1]; LMAX = float(sys.argv[2]) if len(sys.argv) > 2 else 14
VD, VR, JW = islem.VIA_D, islem.VIA_DR, islem.JUMPER_W

def islands(b):
    z = [z for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname() == 'GND'][0]
    ps = z.GetFilledPolysList(pcbnew.B_Cu)
    out = []
    for i in range(ps.OutlineCount()):
        ol = ps.Outline(i)
        pts = [(TM(ol.CPoint(k).x), TM(ol.CPoint(k).y)) for k in range(ol.PointCount())]
        npad = sum(1 for p in b.GetPads() if p.GetNetname() == 'GND' and ps.Contains(p.GetPosition(), i))
        out.append((pts, npad))
    return out

def dist_pts(a, c, pts):
    # parça ile çokgen kenarı arası (kaba: köşe noktalarına)
    return min(seg_pt(*a, *c, *q) for q in pts[::2]) if pts else 1e9

def try_once():
    b = islem.load(d)
    isl = [x for x in islands(b) if x[1] > 0]
    n0 = len(isl)
    if n0 <= 1:
        return n0, []
    edge = islem.edge_box(b)
    areas = [p for nm, p in islem.rule_area_polys(b)]
    fpads = [(p.GetNetname(), islem.pad_poly(p, pcbnew.F_Cu), islem.xy(p.GetPosition())) for p in b.GetPads()]
    vias = [islem.xy(v.GetPosition()) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
    jl = [(islem.xy(t.GetStart()), islem.xy(t.GetEnd())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu]
    padpos = {(round(q[0], 2), round(q[1], 2)) for n, p, q in fpads}
    cands = []
    for t in b.GetTracks():
        if t.Type() != pcbnew.PCB_TRACE_T or t.GetLayer() != pcbnew.B_Cu or t.GetNetname() == 'GND' or t.IsLocked():
            continue
        a, c = islem.xy(t.GetStart()), islem.xy(t.GetEnd())
        L = math.dist(a, c)
        if L < 4.5 or L > LMAX:
            continue
        lim = TM(t.GetWidth()) / 2 + 0.8 + 1.0
        near = [i for i, (pts, npd) in enumerate(isl) if dist_pts(a, c, pts) < lim]
        if len(near) >= 2:
            cands.append((L, t, a, c))
    cands.sort(key=lambda x: x[0])
    obs = islem.build_obstacles(b, pcbnew.B_Cu)
    out = []
    for L, t, a, c in cands:
        net = t.GetNetname()
        # uçlar: pad ise ortak delik, değilse geçiş deliği
        okk = True
        for e in (a, c):
            if (round(e[0], 2), round(e[1], 2)) in padpos:
                continue
            if not (all(seg_poly(e, e, p) >= VD / 2 + 0.2 for p in areas) and
                    islem.clearance_ok(e, e, VD, net, [o for o in obs if o.ref is not t], 0.8, edge) and
                    all(math.dist(u, e) >= VD + 0.8 for u in vias)):
                okk = False; break
        if not okk:
            continue
        if any(seg_poly(a, c, p) < 0.3 + JW / 2 for p in areas):
            continue
        bad = False
        for n2, p, q in fpads:
            if point_in_poly(a[0], a[1], p) or point_in_poly(c[0], c[1], p):
                continue
            if seg_poly(a, c, p) < 0.8 + JW / 2:
                bad = True; break
        if bad or any(seg_pt(*a, *c, *u) < VD / 2 + 0.8 + JW / 2 for u in vias if u not in (a, c)) or \
                any(seg_seg(a, c, e, f) < 0.8 + JW for e, f in jl):
            continue
        out.append((net, a, c, L))
    return n0, out

def apply(net, a, c):
    b = islem.load(d)
    for z in [z for z in b.Zones() if not z.GetIsRuleArea()]:
        pass
    key = lambda q: (round(q[0], 3), round(q[1], 3))
    tr = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and t.GetNetname() == net
          and {key(islem.xy(t.GetStart())), key(islem.xy(t.GetEnd()))} == {key(a), key(c)}]
    padpos = {key(islem.xy(p.GetPosition())): p for p in b.GetPads()}
    ni = b.FindNet(net)
    for e in (a, c):
        if key(e) in padpos:
            padpos[key(e)].SetDrillSize(pcbnew.VECTOR2I(MM(1.2), MM(1.2)))
        else:
            v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(MM(e[0]), MM(e[1]))); v.SetWidth(MM(VD)); v.SetDrill(MM(VR)); v.SetNet(ni); b.Add(v)
    j = pcbnew.PCB_TRACK(b); j.SetStart(pcbnew.VECTOR2I(MM(a[0]), MM(a[1]))); j.SetEnd(pcbnew.VECTOR2I(MM(c[0]), MM(c[1])))
    j.SetLayer(pcbnew.F_Cu); j.SetWidth(MM(JW)); j.SetNet(ni); b.Add(j)
    for t in tr:
        b.Remove(t)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    b.Save(islem.P(d))

if __name__ == '__main__':
    bad = set()
    for it in range(30):
        n0, cl = try_once()
        cl = [c for c in cl if (c[0], c[1], c[2]) not in bad]
        if not cl:
            print('ada', n0, 'aday kalmadi'); break
        net, a, cc, L = cl[0]
        bk = d + '_gk'
        if os.path.exists(bk): shutil.rmtree(bk)
        shutil.copytree(d, bk)
        apply(net, a, cc)
        n1, _ = try_once()
        print(f'{net} {a}->{cc} {L:.1f} mm: ada {n0} -> {n1}', flush=True)
        if n1 >= n0:
            shutil.rmtree(d); shutil.move(bk, d); bad.add((net, a, cc))
        else:
            shutil.rmtree(bk)
