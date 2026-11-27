#!/usr/bin/env python3
"""Q1 (JFET) ped harfleri: etiket.py KLASOR  — G/S/D harflerini pedlerin dış tarafına koyar (F.Fab + F.SilkS)."""
import sys, os, math
import pcbnew
NAME = 'amfi_yeni'
d = sys.argv[1]; p = os.path.join(d, NAME + '.kicad_pcb')
b = pcbnew.LoadBoard(p); M = pcbnew.FromMM
fp = b.FindFootprintByReference('Q1')
names = {'1': 'G', '2': 'S', '3': 'D'}
old = [g for g in fp.GraphicalItems() if g.GetClass() == 'PCB_TEXT' and g.GetText() in ('G', 'S', 'D')]
for g in old:
    fp.Remove(g)
pads = list(fp.Pads())
cx = sum(pd.GetPosition().x for pd in pads) / len(pads); cy = sum(pd.GetPosition().y for pd in pads) / len(pads)
for pd in pads:
    q = pd.GetPosition(); dx, dy = q.x - cx, q.y - cy; L = math.hypot(dx, dy) or 1
    pos = pcbnew.VECTOR2I(int(q.x + dx / L * M(3.0)), int(q.y + dy / L * M(3.0)))
    for lay in (pcbnew.F_SilkS, pcbnew.F_Fab):
        t = pcbnew.PCB_TEXT(fp); t.SetText(names[pd.GetNumber()]); t.SetLayer(lay); t.SetPosition(pos)
        t.SetTextSize(pcbnew.VECTOR2I(M(1.6), M(1.6))); t.SetTextThickness(M(0.3)); fp.Add(t)
b.Save(p)
print('Q1 etiketleri yazildi')
