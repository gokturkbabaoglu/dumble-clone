#!/usr/bin/env python3
"""ovalkontrol.py KLASOR : U1/TR1/D2 oval pedlerine giren her alt iz pede UZUN UCUNDAN mı giriyor ve ped ucunda mı bitiyor"""
import sys, os, math, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import seg_seg, seg_pt
T = pcbnew.ToMM
b = pcbnew.LoadBoard(os.path.join(sys.argv[1], 'amfi_yeni.kicad_pcb'))
bad = 0; n = 0
for ref in ('U1', 'TR1', 'D2'):
    fp = b.FindFootprintByReference(ref)
    for p in fp.Pads():
        c = (T(p.GetPosition().x), T(p.GetPosition().y)); bb = p.GetBoundingBox()
        u = (1, 0) if bb.GetWidth() > bb.GetHeight() else (0, 1)
        for t in b.GetTracks():
            if t.Type() != pcbnew.PCB_TRACE_T or t.GetLayer() != pcbnew.B_Cu or t.GetNetname() != p.GetNetname():
                continue
            s, e = (T(t.GetStart().x), T(t.GetStart().y)), (T(t.GetEnd().x), T(t.GetEnd().y))
            ins = [q for q in (s, e) if p.HitTest(pcbnew.VECTOR2I(pcbnew.FromMM(q[0]), pcbnew.FromMM(q[1])))]
            if not ins:
                # pede girmeyen iz pedin kenarına değiyor mu (yandan temas)
                poly = p.GetEffectivePolygon(pcbnew.B_Cu, pcbnew.ERROR_INSIDE).Outline(0)
                pts0 = [(T(poly.CPoint(i).x), T(poly.CPoint(i).y)) for i in range(poly.PointCount())]
                pts = []
                for i in range(len(pts0)):   # kenarları 0,1 mm'de örnekle (düz kenarların ortası da sayılsın)
                    a_, b_ = pts0[i], pts0[(i + 1) % len(pts0)]
                    k = max(1, int(math.dist(a_, b_) / 0.1))
                    pts += [(a_[0] + (b_[0] - a_[0]) * j / k, a_[1] + (b_[1] - a_[1]) * j / k) for j in range(k)]
                hw = T(t.GetWidth()) / 2 - 1e-3
                # izin değdiği ped kenarı noktaları; hepsi pedin uç bölgesindeyse (|eksen| >= 1,3) uzun uçtan temas, kabul
                touch = [q for q in pts if seg_pt(*s, *e, *q) < hw]
                side = [q for q in touch if abs((q[0] - c[0]) * u[0] + (q[1] - c[1]) * u[1]) < 1.3]
                if side:
                    print(f'{ref}.{p.GetNumber():2s} {p.GetNetname()[:16]:16s} YANDAN TEMAS: iz {s}-{e} HATA'); bad += 1
                continue
            P = min((s, e), key=lambda q: math.dist(q, c)); F = e if P == s else s
            n += 1
            dx, dy = P[0] - c[0], P[1] - c[1]; proj = dx * u[0] + dy * u[1]; perp = abs(dx * u[1] - dy * u[0])
            vx, vy = P[0] - F[0], P[1] - F[1]; L = math.hypot(vx, vy); cosd = (vx * u[0] + vy * u[1]) / L if L else 0
            ok = abs(proj) >= 1.4 and perp <= 0.25 and abs(cosd) >= 0.86 and cosd * proj < 0
            w = T(t.GetWidth())
            print(f'{ref}.{p.GetNumber():2s} {p.GetNetname()[:16]:16s} uc_merkezden {abs(proj):.2f} yan {perp:.2f} aci_cos {abs(cosd):.2f} iz {w:.1f} {"TAMAM" if ok else "HATA"}')
            bad += not ok
print(f'oval giris: {n} iz, {bad} hata')
sys.exit(min(bad, 100))
