#!/usr/bin/env python3
"""Hedefli tel: kopru.py KLASOR NET REF.PIN(kaynak grup) [yaricap]
Kaynak pinin grubundan, alt yüzde düz/L bakır ile ulaşılan bir geçiş deliği (V1) ve ağın diğer grubunda
(geçiş deliği V2 veya >=3 mm ped) arasında düz tel arar; parça gövdesi/ped/delik/tel kurallarına uyar.
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, islem
from geo import seg_poly, seg_pt, seg_seg, point_in_poly
MM = pcbnew.FromMM; TM = pcbnew.ToMM
d, net, src = sys.argv[1], sys.argv[2], sys.argv[3]
R = float(sys.argv[4]) if len(sys.argv) > 4 else 15
b = islem.load(d); edge = islem.edge_box(b)
areas = [p for n, p in islem.rule_area_polys(b)]
obs = islem.build_obstacles(b, pcbnew.B_Cu)
fpads = [(p.GetNetname(), islem.pad_poly(p, pcbnew.F_Cu)) for p in b.GetPads()]
vias = [islem.xy(v.GetPosition()) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
jl = [(islem.xy(t.GetStart()), islem.xy(t.GetEnd())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu]
VD, VR, JW, CW = islem.VIA_D, islem.VIA_DR, islem.JUMPER_W, 1.5
groups = islem.islands(b)[net]
r_, n_ = src.split('.')
gs = [g for g in groups if any(p.GetParentFootprint().GetReference() == r_ and p.GetNumber() == n_ for p in g['pads'])][0]
others = [g for g in groups if g is not gs]
def inside(q, m):
    return edge[0] + m <= q[0] <= edge[2] - m and edge[1] + m <= q[1] <= edge[3] - m
def via_ok(v):
    return inside(v, 1.0 + VD / 2) and all(seg_poly(v, v, p) >= VD / 2 + 0.2 for p in areas) and \
        islem.clearance_ok(v, v, VD, net, obs, 0.8, edge) and all(math.dist(u, v) >= VD + 0.8 for u in vias)
big = (edge[0] - 50, edge[1] - 50, edge[2] + 50, edge[3] + 50)
cu = lambda a, c: islem.clearance_ok(a, c, CW, net, obs, 0.8, big)
def pts_of(g):
    out = [islem.xy(p.GetPosition()) for p in g['pads']]
    for t in g['tracks']:
        if t.GetClass() == 'PCB_TRACK' and t.GetLayer() == pcbnew.B_Cu:
            a, c = islem.xy(t.GetStart()), islem.xy(t.GetEnd()); n = max(1, int(math.dist(a, c)))
            out += [(a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n) for i in range(n + 1)]
    return out
def reach(g):
    """(via, [segs]) : gruptan düz veya L bakırla ulaşılan geçiş noktaları"""
    P = pts_of(g); cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
    res = []
    for p in g['pads']:
        q = islem.xy(p.GetPosition())
        if min(TM(p.GetSize(pcbnew.B_Cu).x), TM(p.GetSize(pcbnew.B_Cu).y)) >= 3.0 and all(seg_poly(q, q, a) >= 0.5 for a in areas):
            res.append((q, [], 'PAD'))
    for ix in range(int(-4 * R), int(4 * R) + 1):
        for iy in range(int(-4 * R), int(4 * R) + 1):
            v = None
            for p in P:
                pass
            v0 = (round(P[0][0] + ix * 0.5, 2), round(P[0][1] + iy * 0.5, 2)) if len(P) == 1 else None
            break
        break
    # ızgara: grubun tüm noktalarının çevresi
    seen = set()
    for p0 in P:
        for ix in range(-int(2 * R), int(2 * R) + 1):
            for iy in range(-int(2 * R), int(2 * R) + 1):
                v = (round((p0[0] + ix * 0.5) * 2) / 2, round((p0[1] + iy * 0.5) * 2) / 2)
                if v in seen or math.dist(v, p0) > R:
                    continue
                seen.add(v)
                if not via_ok(v):
                    continue
                segs = None
                for q in sorted(P, key=lambda q: math.dist(q, v))[:12]:
                    if cu(q, v):
                        segs = [(q, v)]; break
                    for m in ((q[0], v[1]), (v[0], q[1])):
                        if inside(m, 1.75) and cu(q, m) and cu(m, v):
                            segs = [(q, m), (m, v)]; break
                    if segs:
                        break
                if segs:
                    res.append((v, segs, None))
    return res
def line_ok(a, c, ends):
    for p in areas:
        if seg_poly(a, c, p) < 0.3 + JW / 2:
            return False
    for n2, p in fpads:
        if any(point_in_poly(e[0], e[1], p) for e in ends):
            continue
        if seg_poly(a, c, p) < 0.8 + JW / 2:
            return False
    for u in vias:
        if seg_pt(*a, *c, *u) < VD / 2 + 0.8 + JW / 2:
            return False
    for e, f in jl:
        if seg_seg(a, c, e, f) < 0.8 + JW:
            return False
    return True
A = reach(gs)
B = [x for g in others for x in reach(g)]
print('V1 aday', len(A), 'V2 aday', len(B))
best = None
for a in A:
    for c in B:
        L = math.dist(a[0], c[0])
        if L < 4 or L > 45 or (best and L >= best[0]):
            continue
        cl = sum(math.dist(*s) for s in a[1] + c[1])
        if math.dist(a[0], c[0]) + 0.3 * cl >= (best[0] if best else 1e9):
            continue
        if line_ok(a[0], c[0], [a[0], c[0]]):
            best = (L + 0.3 * cl, a, c)
if not best:
    print('bulunamadi'); sys.exit(1)
_, a, c = best
print('tel', a[0], '->', c[0], 'uzunluk', round(math.dist(a[0], c[0]), 1), 'bakir', a[1], c[1])
ni = b.FindNet(net)
for (v, segs, kind) in (a, c):
    if kind == 'PAD':
        for p in b.GetPads():
            if math.dist(islem.xy(p.GetPosition()), v) < 0.01:
                p.SetDrillSize(pcbnew.VECTOR2I(MM(1.2), MM(1.2)))
        continue
    via = pcbnew.PCB_VIA(b); via.SetPosition(pcbnew.VECTOR2I(MM(v[0]), MM(v[1]))); via.SetWidth(MM(VD)); via.SetDrill(MM(VR)); via.SetNet(ni); b.Add(via)
    for p0, p1 in segs:
        t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(p0[0]), MM(p0[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1])))
        t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(CW)); t.SetNet(ni); b.Add(t)
t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(a[0][0]), MM(a[0][1]))); t.SetEnd(pcbnew.VECTOR2I(MM(c[0][0]), MM(c[0][1])))
t.SetLayer(pcbnew.F_Cu); t.SetWidth(MM(JW)); t.SetNet(ni); b.Add(t)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(islem.P(d))
print('kaydedildi')
