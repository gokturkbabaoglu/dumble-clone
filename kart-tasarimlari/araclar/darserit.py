#!/usr/bin/env python3
"""darserit.py KLASOR [GENISLIK=1.5] : GND kaplamasında GENISLIK'ten dar şerit var mı (morfolojik açma ile)
Kaplama GENISLIK/2 daraltılıp aynı miktar genişletilir; geri gelmeyen ve küçük köşe kırpıntısından büyük bölgeler raporlanır."""
import sys, os, pcbnew
MM, T = pcbnew.FromMM, pcbnew.ToMM
d = sys.argv[1]; W = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
b = pcbnew.LoadBoard(os.path.join(d, 'amfi_yeni.kicad_pcb'))
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
n = 0
for z in b.Zones():
    if z.GetIsRuleArea() or z.GetNetname() != 'GND':
        continue
    ps = z.GetFilledPolysList(pcbnew.B_Cu)
    o = pcbnew.SHAPE_POLY_SET(ps)
    r = MM(W / 2 - 0.01)
    o.Deflate(r, pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, MM(0.005))
    o.Inflate(r, pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, MM(0.005))
    diff = pcbnew.SHAPE_POLY_SET(ps)
    diff.BooleanSubtract(o)
    for i in range(diff.OutlineCount()):
        ol = diff.Outline(i); bb = ol.BBox(); a = abs(ol.Area()) / 1e12
        w_, h_ = T(bb.GetWidth()), T(bb.GetHeight())
        if a > 0.15 and max(w_, h_) > 0.8:   # köşe kırpıntılarını ele
            n += 1
            print(f'dar bolge: ({T(bb.GetCenter().x):.1f}, {T(bb.GetCenter().y):.1f})  {w_:.1f}x{h_:.1f} mm  alan {a:.2f} mm2')
print(f'darserit: {W} mm altinda {n} bolge')
