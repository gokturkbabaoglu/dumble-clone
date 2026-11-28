"""telped.py KLASOR : ucu PTH pedde biten her tel (F.Cu) için ped deliği 1,2 mm (tel + bacak aynı delik)."""
import sys, pcbnew
d = sys.argv[1]; P = d + '/amfi_yeni.kicad_pcb'
b = pcbnew.LoadBoard(P)
TM = pcbnew.ToMM
key = lambda v: (round(TM(v.x), 2), round(TM(v.y), 2))
ends = set()
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
        ends |= {key(t.GetStart()), key(t.GetEnd())}
big = []
for p in b.GetPads():
    if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and key(p.GetPosition()) in ends and TM(p.GetDrillSize().x) < 1.19:
        p.SetDrillSize(pcbnew.VECTOR2I(pcbnew.FromMM(1.2), pcbnew.FromMM(1.2)))
        big.append(p.GetParentFootprint().GetReference() + '.' + p.GetNumber())
b.Save(P)
print('telped: delik 1,2 mm:', big)
