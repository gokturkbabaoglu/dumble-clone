#!/usr/bin/env python3
"""izdentele.py KLASOR AG X0 Y0 X1 Y1 [DX] : AG'ın (X0,Y0)-(X1,Y1) alt iz parçasını yatay/dikey atlama teline çevirir
(iki uçta tel deliği; DX verilirse tel DX kadar yana kaydırılır, uçlara kısa alt saplama eklenir). GND kaplaması birleşsin diye."""
import sys, os, math, pcbnew
MM, T = pcbnew.FromMM, pcbnew.ToMM
d, net = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(float, sys.argv[3:7]); dx = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
P = os.path.join(d, 'amfi_yeni.kicad_pcb')
b = pcbnew.LoadBoard(P); ni = b.FindNet(net)
hit = None
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and t.GetNetname() == net:
        s, e = (T(t.GetStart().x), T(t.GetStart().y)), (T(t.GetEnd().x), T(t.GetEnd().y))
        if {(round(s[0], 2), round(s[1], 2)), (round(e[0], 2), round(e[1], 2))} == {(round(x0, 2), round(y0, 2)), (round(x1, 2), round(y1, 2))}:
            hit = t
w = T(hit.GetWidth())
b.Remove(hit)
ends = []
for (x, y) in ((x0, y0), (x1, y1)):
    vx, vy = x + dx, y
    if dx:
        st = pcbnew.PCB_TRACK(b); st.SetStart(pcbnew.VECTOR2I(MM(x), MM(y))); st.SetEnd(pcbnew.VECTOR2I(MM(vx), MM(vy)))
        st.SetLayer(pcbnew.B_Cu); st.SetWidth(MM(w)); st.SetNet(ni); b.Add(st)
    v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(MM(vx), MM(vy))); v.SetWidth(MM(2.6)); v.SetDrill(MM(0.9)); v.SetNet(ni); b.Add(v)
    ends.append((vx, vy))
tw = pcbnew.PCB_TRACK(b); tw.SetStart(pcbnew.VECTOR2I(MM(ends[0][0]), MM(ends[0][1]))); tw.SetEnd(pcbnew.VECTOR2I(MM(ends[1][0]), MM(ends[1][1])))
tw.SetLayer(pcbnew.F_Cu); tw.SetWidth(MM(1.0)); tw.SetNet(ni); b.Add(tw)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(P)
print('izdentele:', net, ends)
