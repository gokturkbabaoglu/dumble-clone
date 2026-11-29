#!/usr/bin/env python3
"""v12-final 1. adım: v12 yerleşimini dikeyde sıkıştırır (yönler, sıra ve X konumları aynı kalır).
sikistir.py KAYNAK.kicad_pcb CIKTI_yer.json ALFA BOSLUK [XBOSLUK]
- Ön panel (alt kenar) sabit; her parça aşağıdaki parçalara (x aralığı XBOSLUK payla örtüşenler) BOSLUK kalana kadar
  iner (tam sıkıştırma), sonra asıl konum ile tam sıkıştırma arasında ALFA oranında ara konum alınır
  (0 = v12, 1 = tam sıkışık). Doğrusal ara konum çakışma üretmez (sıra korunur).
- Kart üst kenarı en üstteki parçanın 1 mm üstüne iner.
"""
import json, sys
import pcbnew
TM = pcbnew.ToMM
src, out, alfa, gap = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
xgap = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
b = pcbnew.LoadBoard(src)
e = b.GetBoardEdgesBoundingBox()
X0, Y0, X1, Y1 = TM(e.GetLeft()), TM(e.GetTop()), TM(e.GetRight()), TM(e.GetBottom())
PANEL = {'J1', 'J2', 'RV1', 'RV2', 'RV3', 'RV4', 'D2'}
parts = []
for fp in b.GetFootprints():
    bb = fp.GetBoundingBox(False)   # gövde + pedler (yazılar hariç)
    cy = fp.GetCourtyard(pcbnew.F_CrtYd)
    if cy.OutlineCount():
        bb.Merge(cy.BBox())
    p = fp.GetPosition()
    parts.append(dict(ref=fp.GetReference(), x=TM(p.x), y=TM(p.y), a=fp.GetOrientationDegrees(),
                      x0=TM(bb.GetLeft()), x1=TM(bb.GetRight()), t=TM(bb.GetTop()), bo=TM(bb.GetBottom())))
# tam sıkıştırma: alttan yukarı
parts.sort(key=lambda q: -q['bo'])
placed = []
for q in parts:
    if q['ref'] in PANEL:
        q['dy'] = 0.0
    else:
        lim = Y1 - 1.0 - q['bo']          # kart altına kadar
        for r in placed:
            if r['x0'] - xgap < q['x1'] and q['x0'] < r['x1'] + xgap and r['t'] + r['dy'] >= q['bo'] - 1e-6:
                lim = min(lim, (r['t'] + r['dy']) - gap - q['bo'])
        q['dy'] = max(0.0, lim)
    placed.append(q)
pl = {}
top = 1e9
for q in parts:
    dy = alfa * q['dy']
    pl[q['ref']] = [round(q['x'], 3), round(q['y'] + dy, 3), q['a']]
    top = min(top, q['t'] + dy)
y0 = round(top - 1.0, 2)
pl['_kenar'] = [X0 + 0.05, y0, X1 - 0.05, Y1 - 0.05]
json.dump(pl, open(out, 'w'), indent=0)
print(f'alfa {alfa} bosluk {gap}: kart {X1 - X0:.1f} x {Y1 - y0:.1f} mm')
