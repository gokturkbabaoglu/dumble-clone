"""GND bakırının DC direnç ağı: B.Cu GND kaplama + GND izleri + GND pedleri, 0,2 mm ızgara,
35 µm bakır (0,491 mΩ/kare). Teller (G10–G15 çiftleri, iki pedi de GND olan köprüler) 0,5 mm² tel direnci.
Kullanım: gndag.py etiket kart.kicad_pcb [etiket kart ...]"""
import sys, json, math
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
from PIL import Image, ImageDraw
import pcbnew

H = 0.2            # mm ızgara
RS = 1.72e-8 / 35e-6   # Ω/kare
TEL = 1.72e-8 / 0.5e-6 / 1000  # Ω/mm, 0,5 mm²
TEL_CIFT = [("G10", "G11"), ("G12", "G13"), ("G14", "G15")]

def poly_set_draw(dr, ps, x0, y0):
    for i in range(ps.OutlineCount()):
        def pts(lc):
            return [((pcbnew.ToMM(lc.CPoint(k).x) - x0) / H, (pcbnew.ToMM(lc.CPoint(k).y) - y0) / H)
                    for k in range(lc.PointCount())]
        o = pts(ps.Outline(i))
        if len(o) > 2: dr.polygon(o, fill=1)
        for j in range(ps.HoleCount(i)):
            h = pts(ps.Hole(i, j))
            if len(h) > 2: dr.polygon(h, fill=0)

def analiz(yol):
    b = pcbnew.LoadBoard(yol)
    f = pcbnew.ZONE_FILLER(b); f.Fill(b.Zones())
    bb = b.GetBoardEdgesBoundingBox()
    x0, y0 = pcbnew.ToMM(bb.GetX()) - 2, pcbnew.ToMM(bb.GetY()) - 2
    W = int((pcbnew.ToMM(bb.GetWidth()) + 4) / H) + 1
    Hh = int((pcbnew.ToMM(bb.GetHeight()) + 4) / H) + 1
    img = Image.new("1", (W, Hh), 0); dr = ImageDraw.Draw(img)
    for z in b.Zones():
        if z.GetNetname() == "GND" and not z.GetIsRuleArea() and z.IsOnLayer(pcbnew.B_Cu):
            poly_set_draw(dr, z.GetFilledPolysList(pcbnew.B_Cu), x0, y0)
    pedler = {}
    for t in b.GetTracks():
        if t.GetNetname() == "GND" and t.IsOnLayer(pcbnew.B_Cu):
            ps = pcbnew.SHAPE_POLY_SET(); t.TransformShapeToPolygon(ps, pcbnew.B_Cu, 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
            poly_set_draw(dr, ps, x0, y0)
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetNetname() != "GND": continue
            ps = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps, pcbnew.B_Cu, 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
            poly_set_draw(dr, ps, x0, y0)
            c = p.GetPosition()
            pedler[f"{fp.GetReference()}.{p.GetNumber()}"] = (int(round((pcbnew.ToMM(c.x) - x0) / H)), int(round((pcbnew.ToMM(c.y) - y0) / H)))
    m = np.array(img, dtype=bool)  # [y, x]
    idx = -np.ones(m.shape, dtype=np.int64); n = int(m.sum()); idx[m] = np.arange(n)
    g = 1.0 / RS
    rows, cols, vals = [], [], []
    for a, bb_ in [(idx[:, :-1], idx[:, 1:]), (idx[:-1, :], idx[1:, :])]:
        ok = (a >= 0) & (bb_ >= 0); rows.append(a[ok]); cols.append(bb_[ok])
    r = np.concatenate(rows); c = np.concatenate(cols); v = np.full(len(r), g)
    # teller
    teller = []
    refs = {fp.GetReference(): fp for fp in b.GetFootprints()}
    for a1, a2 in TEL_CIFT:
        if a1 in refs and a2 in refs:
            teller.append((f"{a1}.1", f"{a2}.1", pcbnew.ToMM((refs[a1].GetPosition() - refs[a2].GetPosition()).EuclideanNorm())))
    for ref, fp in refs.items():
        ps_ = list(fp.Pads())
        if len(ps_) == 2 and all(p.GetNetname() == "GND" for p in ps_):
            teller.append((f"{ref}.1", f"{ref}.2", pcbnew.ToMM((ps_[0].GetPosition() - ps_[1].GetPosition()).EuclideanNorm())))
    er, ec, ev = [], [], []
    for p1, p2, L in teller:
        i1 = idx[pedler[p1][1], pedler[p1][0]]; i2 = idx[pedler[p2][1], pedler[p2][0]]
        er.append(i1); ec.append(i2); ev.append(1.0 / max(TEL * L, 1e-6))
    r = np.concatenate([r, er]).astype(np.int64); c = np.concatenate([c, ec]).astype(np.int64); v = np.concatenate([v, ev])
    G = sp.coo_matrix((v, (r, c)), shape=(n, n)); G = G + G.T
    L = sp.diags(np.asarray(G.sum(axis=1)).ravel()) - G
    L = L.tocsc()
    nod = {k: idx[y, x] for k, (x, y) in pedler.items()}
    eksik = [k for k, i in nod.items() if i < 0]
    # tek bağlı bileşen mi?
    ncomp, lab = sp.csgraph.connected_components(G, directed=False)
    big = np.bincount(lab).argmax()
    ada = sorted(k for k, i in nod.items() if i >= 0 and lab[i] != big)
    ref = nod["U2.3"]
    keep = np.ones(n, bool); keep[ref] = False
    keep &= (lab == lab[ref])
    kidx = np.where(keep)[0]; pos = -np.ones(n, np.int64); pos[kidx] = np.arange(len(kidx))
    Lr = L[kidx][:, kidx]
    lu = spl.splu(Lr.tocsc())
    def coz(kaynak, akim=1.0):
        bvec = np.zeros(len(kidx)); bvec[pos[nod[kaynak]]] = akim
        V = np.zeros(n); V[kidx] = lu.solve(bvec); return V
    out = {"teller": teller, "ada": ada, "eksik": eksik}
    # U2.3'e direnç (mΩ)
    hedef = ["TB2.2", "TB1.2", "C1.2", "C7.2", "C6.2", "C24.2", "C23.2", "J1.S", "U1.4"]
    out["R_U2.3"] = {}
    for h in hedef:
        if h in nod and nod[h] >= 0 and lab[nod[h]] == lab[ref]:
            V = coz(h); out["R_U2.3"][h] = round(V[nod[h]] * 1000, 2)
    # Ortak empedans: 1 A hoparlör dönüşü TB2.2 -> U2.3 ve 1 A besleme dönüşü U2.3 -> TB1.2.
    giris = ["J1.S", "R6.2", "RV4.1", "U1.4", "U1.2", "R10.2"]
    def yayilim(V):
        vs = {k: V[nod[k]] * 1000 for k in giris if k in nod and nod[k] >= 0}
        return round(max(vs.values()) - min(vs.values()), 3), {k: round(x, 2) for k, x in vs.items()}
    Vh = coz("TB2.2")                          # hoparlör dönüşü
    Vb = -coz("TB1.2")                         # besleme: U2.3'ten TB1.2'ye 1 A  (TB1.2 en düşük)
    tum = ["J1.S","R6.2","U1.4","RV3.1","R29.2","R24.2","C21.2","C24.2","C6.2","C7.2","C1.2","TB1.2","TB2.2","C23.2","RV1.1","R31.2"]
    out["hoparlor_1A_U2.3_gore_mV"] = {k: round(Vh[nod[k]]*1000,2) for k in tum if k in nod}
    out["besleme_1A_U2.3_gore_mV"] = {k: round(Vb[nod[k]]*1000,2) for k in tum if k in nod}
    out["bakir_hucre"] = n
    import os
    if os.environ.get("HARITA"):
        for ad, V in [("hoparlor", Vh), ("besleme", Vb)]:
            P = np.full(m.shape, np.nan); P[m] = V[idx[m]]
            gx = np.zeros(m.shape); gy = np.zeros(m.shape)
            d = np.diff(P, axis=1); d = np.nan_to_num(d); gx[:, :-1] += np.abs(d); 
            d = np.diff(P, axis=0); d = np.nan_to_num(d); gy[:-1, :] += np.abs(d)
            J = np.hypot(gx, gy) / RS          # A per hücre kenarı
            lg = np.log10(J + 1e-6); lo, hi = -4.0, -1.0
            t = np.clip((lg - lo) / (hi - lo), 0, 1)
            rgb = np.zeros(m.shape + (3,), np.uint8)
            rgb[m] = [60, 60, 70]
            col = (np.stack([255 * t, 255 * np.clip(2 * t - 1, 0, 1), 40 * (1 - t)], -1)).astype(np.uint8)
            sel = m & (t > 0)
            rgb[sel] = col[sel]
            im = Image.fromarray(rgb).resize((m.shape[1] * 2, m.shape[0] * 2), Image.NEAREST)
            dr2 = ImageDraw.Draw(im)
            for k in ["U2.3", "TB1.2", "TB2.2", "C1.2", "C7.2", "C6.2", "J1.S", "U1.4", "R29.2", "G10.1", "G11.1", "G12.1", "G13.1", "G14.1", "G15.1"]:
                if k in pedler:
                    x, y = pedler[k]; dr2.ellipse([2*x-6, 2*y-6, 2*x+6, 2*y+6], outline=(0, 255, 255), width=2)
                    dr2.text((2*x+8, 2*y-8), k, fill=(0, 255, 255))
            im.save(f"{os.environ['HARITA']}_{os.path.basename(os.path.dirname(yol))[:6]}_{ad}.png")
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; sonuc = {}
    for i in range(0, len(a), 2):
        sonuc[a[i]] = analiz(a[i + 1])
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
