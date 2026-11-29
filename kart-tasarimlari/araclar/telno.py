"""telno.py KLASOR : atlama tellerinin yanına Eco1.User katmanına 'T<n>' (kalın güç telinde 'T<n> GÜÇ') yazar.
Numara README tablosuyla aynı sıradır: uzunluk azalan, eşitlikte küçük uç koordinatı (rapor.py ile aynı anahtar).
Eco1.User yalnız 06-teller-ustten.pdf'e basılır (lazer çıktısına girmez)."""
import sys, os, math, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import telkural as TK
TM, FM = pcbnew.ToMM, pcbnew.FromMM
d = sys.argv[1]; P = os.path.join(d, 'amfi_yeni.kicad_pcb')
b = pcbnew.LoadBoard(P)
OLD = [g for g in b.GetDrawings() if g.GetLayer() == pcbnew.Eco1_User and g.GetClass() == 'PCB_TEXT']
ws = []
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
        a = (round(TM(t.GetStart().x), 2), round(TM(t.GetStart().y), 2)); c = (round(TM(t.GetEnd().x), 2), round(TM(t.GetEnd().y), 2))
        ws.append((-round(math.dist(a, c), 1), min(a, c), a, c, TM(t.GetWidth()) >= 1.5))
ws.sort(key=lambda w: (w[0], w[1]))
FB = [TK.full_box(fp) for fp in b.GetFootprints()]
SEGS = [(w[2], w[3]) for w in ws]
LB = []
for g in OLD:   # eski etiketler (her şey okunduktan sonra silinir; SWIG Remove sonrası liste okumak çöküyor)
    pass
VIAS = [(TM(v.GetPosition().x), TM(v.GetPosition().y)) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
for i, (nl, mn, a, c, guc) in enumerate(ws, 1):
    L = -nl; ux, uy = (c[0] - a[0]) / max(L, 1e-6), (c[1] - a[1]) / max(L, 1e-6)
    txt = f'T{i}' + (' GÜÇ' if guc else '')
    hw, hh = 0.55 * 1.6 * len(txt) / 2 + 0.3, 1.1
    best = None
    for off in (2.2, -2.2, 3.2, -3.2, 4.5, -4.5, 6.0, -6.0, 7.5, -7.5, 9.0, -9.0):
        for al in (0.0, -0.25, 0.25, -0.4, 0.4):
            px = a[0] + (c[0] - a[0]) * (0.5 + al) - uy * off; py = a[1] + (c[1] - a[1]) * (0.5 + al) + ux * off
            box = (px - hw, py - hh, px + hw, py + hh)
            hit = sum(1 for fb in FB if not (box[2] < fb[0] or fb[2] < box[0] or box[3] < fb[1] or fb[3] < box[1]))
            hit += sum(1 for lb in LB if not (box[2] + 0.5 < lb[0] or lb[2] + 0.5 < box[0] or box[3] + 0.3 < lb[1] or lb[3] + 0.3 < box[1]))
            hit += sum(1 for (p0, p1) in SEGS if TK.seg_box_dist(p0, p1, box) < 0.3)
            own = TK.seg_box_dist(a, c, box)
            hit += sum(1 for (p0, p1) in SEGS if (p0, p1) != (a, c) and TK.seg_box_dist(p0, p1, box) <= own + 0.5)   # başka tele daha yakın olmasın
            own_c = TK.seg_pt(*a, *c, px, py)   # etiket MERKEZİ de kendi teline belirgin biçimde daha yakın olsun
            hit += sum(1 for (p0, p1) in SEGS if (p0, p1) != (a, c) and TK.seg_pt(*p0, *p1, px, py) < own_c + 1.0)
            hit += sum(1 for (vx, vy) in VIAS if TK.seg_box_dist((vx, vy), (vx, vy), box) < 1.6)
            sc = hit * 10 + abs(off) * 0.1 + abs(al)
            if best is None or sc < best[0]:
                best = (sc, px, py)
    mx, my = best[1], best[2]
    LB.append((mx - hw, my - hh, mx + hw, my + hh))
    tx = pcbnew.PCB_TEXT(b); tx.SetLayer(pcbnew.Eco1_User)
    tx.SetText(txt); tx.SetPosition(pcbnew.VECTOR2I(FM(mx), FM(my)))
    tx.SetTextSize(pcbnew.VECTOR2I(FM(1.6), FM(1.6))); tx.SetTextThickness(FM(0.25))
    b.Add(tx)
for g in OLD:
    b.Remove(g)
b.Save(P)
print('telno:', len(ws), 'tel etiketlendi,', sum(1 for w in ws if w[4]), 'GÜÇ')
