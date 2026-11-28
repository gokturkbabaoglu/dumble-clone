"""telno.py KLASOR : atlama tellerinin yanına Eco1.User katmanına 'T<n>' (kalın güç telinde 'T<n> GÜÇ') yazar.
Numara README tablosuyla aynı sıradır: uzunluk azalan, eşitlikte küçük uç koordinatı (rapor.py ile aynı anahtar).
Eco1.User yalnız 06-teller-ustten.pdf'e basılır (lazer çıktısına girmez)."""
import sys, os, math, pcbnew
TM, FM = pcbnew.ToMM, pcbnew.FromMM
d = sys.argv[1]; P = os.path.join(d, 'amfi_yeni.kicad_pcb')
b = pcbnew.LoadBoard(P)
for g in list(b.GetDrawings()):
    if g.GetLayer() == pcbnew.Eco1_User and g.GetClass() == 'PCB_TEXT':
        b.Remove(g)
ws = []
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
        a = (round(TM(t.GetStart().x), 2), round(TM(t.GetStart().y), 2)); c = (round(TM(t.GetEnd().x), 2), round(TM(t.GetEnd().y), 2))
        ws.append((-round(math.dist(a, c), 1), min(a, c), a, c, TM(t.GetWidth()) >= 1.5))
ws.sort(key=lambda w: (w[0], w[1]))
for i, (nl, mn, a, c, guc) in enumerate(ws, 1):
    L = -nl; ux, uy = (c[0] - a[0]) / max(L, 1e-6), (c[1] - a[1]) / max(L, 1e-6)
    mx, my = (a[0] + c[0]) / 2 - uy * 2.0, (a[1] + c[1]) / 2 + ux * 2.0
    tx = pcbnew.PCB_TEXT(b); tx.SetLayer(pcbnew.Eco1_User)
    tx.SetText(f'T{i}' + (' GÜÇ' if guc else '')); tx.SetPosition(pcbnew.VECTOR2I(FM(mx), FM(my)))
    tx.SetTextSize(pcbnew.VECTOR2I(FM(1.6), FM(1.6))); tx.SetTextThickness(FM(0.25))
    b.Add(tx)
b.Save(P)
print('telno:', len(ws), 'tel etiketlendi,', sum(1 for w in ws if w[4]), 'GÜÇ')
