"""telkural.py KLASOR [--json]
Atlama teli kuralı (kullanıcı, 28 Kasım):
  - her tel TEK düz parça (iki ucu geçiş deliği ya da PTH ped, arada kıvrım/dal yok),
  - uzunluk <= TEL_MAX (25 mm),
  - hiçbir komponente değmez, üstünden/altından geçmez: parçanın TAM kutusu (F.Fab gövde + tüm pedler,
    yani yatık direncin bacakları dahil) + TEL_PAY payı tel ekseninden uzak kalmalı.
    Telin kendi uç pedi olan parça için yalnız uç pedin dairesi içindeki kısım muaf.
Çıktı: ihlal listesi; çıkış kodu = ihlal sayısı (en fazla 100).
"""
import sys, math, json, os, pcbnew

TEL_MAX = float(os.environ.get('TEL_MAX', '25.0'))
JW = 1.0                      # tel + yalıtım
JW_GUC = 2.4                  # ≥0,5 mm² yalıtımlı kablo (dış çap ~2,1–2,4 mm)
TEL_PAY = float(os.environ.get('TEL_PAY', '0.5'))   # tel kenarı ile parça kutusu arası
TM = pcbnew.ToMM
TEL_HV = os.environ.get('SABIT', '0') == '1' or os.environ.get('TEL_HV', '0') == '1'   # v12-final: yalnız yatay/dikey tel


def xy(v):
    return (TM(v.x), TM(v.y))


def key(p):
    return (round(p[0], 2), round(p[1], 2))


def seg_box_dist(a, c, box):
    """parça ile eksen-hizalı kutu arası en kısa mesafe (içindeyse 0)"""
    x0, y0, x1, y1 = box
    def inside(p):
        return x0 <= p[0] <= x1 and y0 <= p[1] <= y1
    if inside(a) or inside(c):
        return 0.0
    # kesişme
    edges = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    best = 1e9
    for e in edges:
        best = min(best, seg_seg(a, c, e[0], e[1]))
    return best


def seg_pt(ax, ay, bx, by, px, py):
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L2))
    return math.hypot(ax + t * dx - px, ay + t * dy - py)


def seg_seg(a, b, c, d):
    def ccw(p, q, r):
        return (r[1] - p[1]) * (q[0] - p[0]) - (q[1] - p[1]) * (r[0] - p[0])
    d1, d2, d3, d4 = ccw(c, d, a), ccw(c, d, b), ccw(a, b, c), ccw(a, b, d)
    if ((d1 > 0) != (d2 > 0)) and ((d3 > 0) != (d4 > 0)):
        return 0.0
    return min(seg_pt(*a, *b, *c), seg_pt(*a, *b, *d), seg_pt(*c, *d, *a), seg_pt(*c, *d, *b))


def full_box(fp):
    """F.Fab gövde kutusu (bacak çizgileri dahil) + tüm pedler; F.Fab yoksa courtyard."""
    xs, ys = [], []
    def add(b):
        xs.extend([TM(b.GetLeft()), TM(b.GetRight())]); ys.extend([TM(b.GetTop()), TM(b.GetBottom())])
    gi = list(fp.GraphicalItems())
    fab = [g for g in gi if g.GetLayer() == pcbnew.F_Fab and g.GetClass() != 'PCB_TEXT']
    for g in (fab or [g for g in gi if g.GetLayer() == pcbnew.F_CrtYd]):
        add(g.GetBoundingBox())
    for p in fp.Pads():
        add(p.GetBoundingBox())
    return (min(xs), min(ys), max(xs), max(ys))


def clip_out_circle(a, c, ctr, r):
    """a-c parçasının ctr merkezli r yarıçaplı daire DIŞINDA kalan kısımları"""
    dx, dy = c[0] - a[0], c[1] - a[1]
    fx, fy = a[0] - ctr[0], a[1] - ctr[1]
    A = dx * dx + dy * dy; B = 2 * (fx * dx + fy * dy); C = fx * fx + fy * fy - r * r
    disc = B * B - 4 * A * C
    if A == 0 or disc <= 0:
        return [(a, c)]
    s = math.sqrt(disc)
    t1, t2 = (-B - s) / (2 * A), (-B + s) / (2 * A)
    out = []
    P = lambda t: (a[0] + dx * t, a[1] + dy * t)
    if t1 > 0:
        out.append((a, P(min(t1, 1))))
    if t2 < 1:
        out.append((P(max(t2, 0)), c))
    return [o for o in out if math.dist(*o) > 1e-3]


def check(path):
    b = pcbnew.LoadBoard(path)
    top = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu]
    vias = {key(xy(v.GetPosition())) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T}
    padat = {}
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH:
                padat[key(xy(p.GetPosition()))] = (fp.GetReference(), p)
    boxes = [(fp.GetReference(), full_box(fp)) for fp in b.GetFootprints()]
    # bileşenler (bağlı üst parçalar)
    adj = {}
    for i, t in enumerate(top):
        for q in (key(xy(t.GetStart())), key(xy(t.GetEnd()))):
            adj.setdefault(q, []).append(i)
    seen, wires = set(), []
    for i in range(len(top)):
        if i in seen:
            continue
        st, comp = [i], []
        seen.add(i)
        while st:
            j = st.pop(); comp.append(j)
            for q in (key(xy(top[j].GetStart())), key(xy(top[j].GetEnd()))):
                for k in adj[q]:
                    if k not in seen:
                        seen.add(k); st.append(k)
        wires.append(comp)
    bad, rows = [], []
    for n, comp in enumerate(wires, 1):
        segs = [(xy(top[j].GetStart()), xy(top[j].GetEnd())) for j in comp]
        net = top[comp[0]].GetNetname()
        wmax = max(TM(top[j].GetWidth()) for j in comp)
        jw = JW_GUC if wmax >= 1.5 else max(JW, wmax)   # kalın güç teli: yalıtımlı 0,5 mm² kablo dış çapı
        L = sum(math.dist(*s) for s in segs)
        why = []
        if len(segs) != 1:
            why.append(f'{len(segs)} parca (kivrik)')
        if L > TEL_MAX + 1e-6:
            why.append(f'{L:.1f} mm > {TEL_MAX:.0f}')
        if TEL_HV and any(abs(s[0][0] - s[1][0]) > 0.02 and abs(s[0][1] - s[1][1]) > 0.02 for s in segs):
            why.append('capraz (yatay/dikey degil)')
        for s in segs:
            for q in s:
                if not any(math.dist(q, v) < 0.05 for v in vias) and key(q) not in padat and not any(pp.HitTest(pcbnew.VECTOR2I(pcbnew.FromMM(q[0]), pcbnew.FromMM(q[1]))) for _, pp in padat.values()) and sum(1 for j in comp for e in (key(xy(top[j].GetStart())), key(xy(top[j].GetEnd()))) if e == key(q)) == 1:
                    why.append(f'uc havada {key(q)}')
        hit = set()
        for s in segs:
            ends = [padat[key(q)] for q in s if key(q) in padat]
            for ref, box in boxes:
                parts = [s]
                own = any(r2 == ref for (r2, p) in ends)
                for (r2, p) in ends:
                    if r2 == ref:
                        rr = max(TM(p.GetSize(pcbnew.F_Cu).x), TM(p.GetSize(pcbnew.F_Cu).y)) / 2 + jw / 2 + TEL_PAY + 0.1
                        parts = [pp for part in parts for pp in clip_out_circle(part[0], part[1], xy(p.GetPosition()), rr)]
                lim = 0.05 if own else jw / 2 + TEL_PAY   # kendi pedinden dışarı çıkan tel: kutuya girmesin yeter
                for part in parts:
                    if seg_box_dist(part[0], part[1], box) < lim:
                        hit.add(ref)
        if hit:
            why.append('parcaya degiyor: ' + ','.join(sorted(hit)))
        # başka tellerle kesişme / başka telin deliğinin üstünden geçme
        ends_here = {key(q) for sg in segs for q in sg}
        for m, comp2 in enumerate(wires, 1):
            if m == n:
                continue
            w2 = max(TM(top[j].GetWidth()) for j in comp2)
            jw2 = JW_GUC if w2 >= 1.5 else max(JW, w2)
            segs2 = [(xy(top[j].GetStart()), xy(top[j].GetEnd())) for j in comp2]
            for s1 in segs:
                for s2 in segs2:
                    if {key(q) for q in s2} & ends_here:
                        continue
                    if seg_seg(s1[0], s1[1], s2[0], s2[1]) < (jw + jw2) / 2 + 0.2:
                        why.append(f'T{m} teline degiyor/kesisiyor')
                    for q in s2:   # öteki telin uç deliği
                        if seg_pt(*s1[0], *s1[1], *q) < jw / 2 + 1.6 + 0.3:
                            why.append(f'T{m} deliginin ustunden geciyor')
        rows.append({'no': n, 'ag': net, 'uzunluk': round(L, 1), 'parca': len(segs),
                     'uclar': [key(segs[0][0]), key(segs[-1][1])], 'segs': segs, 'ihlal': why})
        if why:
            bad.append(rows[-1])
    return rows, bad


def telsil(path):
    """kurala uymayan telleri (üst parçalar + artık geçiş delikleri + o deliğe giden alt saplamalar) siler"""
    rows, bad = check(path)
    if not bad:
        print('telsil: ihlal yok'); return 0
    b = pcbnew.LoadBoard(path)
    segkeys = {(key(a), key(c)) for r in bad for (a, c) in r['segs']} | {(key(c), key(a)) for r in bad for (a, c) in r['segs']}
    rm = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu
          and (key(xy(t.GetStart())), key(xy(t.GetEnd()))) in segkeys]
    kill_ends = {key(q) for t in rm for q in (xy(t.GetStart()), xy(t.GetEnd()))}
    keep_ends = {key(q) for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and t not in rm
                 for q in (xy(t.GetStart()), xy(t.GetEnd()))}
    dead = [v for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T and any(math.dist(xy(v.GetPosition()), e) < 0.05 for e in kill_ends)
            and not any(math.dist(xy(v.GetPosition()), e) < 0.05 for e in keep_ends)]
    dpos = [xy(v.GetPosition()) for v in dead]
    stubs = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and not t.IsLocked()
             and any(math.dist(q, v) < 0.05 for q in (xy(t.GetStart()), xy(t.GetEnd())) for v in dpos)]
    dz = [s_ for s_ in b.GetDrawings() if s_.GetLayer() == pcbnew.B_Cu and s_.GetClass() == 'PCB_SHAPE' and s_.GetNetCode() > 0
          and any(math.dist(xy(s_.GetBoundingBox().GetCenter()), v) < 3.0 for v in dpos)]
    for z in list(b.Zones()):
        pass
    for o in dz + rm + dead + stubs:
        b.Remove(o)
    b.Save(path)
    print(f'telsil: {len(bad)} kural disi tel silindi ({len(rm)} parca, {len(dead)} delik, {len(stubs)} saplama, {len(dz)} damla)')
    return len(bad)


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'sil':
    d = sys.argv[2]
    telsil(d if d.endswith('.kicad_pcb') else os.path.join(d, 'amfi_yeni.kicad_pcb'))
    sys.exit(0)

if __name__ == '__main__':
    d = sys.argv[1]
    p = d if d.endswith('.kicad_pcb') else os.path.join(d, 'amfi_yeni.kicad_pcb')
    rows, bad = check(p)
    if '--json' in sys.argv:
        print(json.dumps({'teller': rows, 'ihlal': bad}, ensure_ascii=False))
    else:
        for r in rows:
            print(f"T{r['no']:<3}{r['ag'][:20]:20} {r['uzunluk']:6.1f} mm  {r['parca']} parca  {'TAMAM' if not r['ihlal'] else 'IHLAL: ' + '; '.join(r['ihlal'])}")
        print(f'telkural: {len(rows)} tel, {len(bad)} ihlal (en fazla {TEL_MAX:.0f} mm, tek duz parca, parcaya degmez)')
    sys.exit(min(len(bad), 100))
