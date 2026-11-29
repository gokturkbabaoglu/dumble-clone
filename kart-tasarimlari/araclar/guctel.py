"""guctel.py KLASOR : güç GND telleri (v8 inceleme bulgusu #1/#2).
Güç katının GND pedlerini (besleme klemensi, hoparlör klemensi, bulk kondansatör, U2 GND...) taşıyan
kaplama adalarını birbirine bağlayan GND telleri "güç teli" sayılır:
  - uçlarındaki geçiş deliği Ø3,2 / 1,3 mm olur (≥0,5 mm² kablo girer),
  - tel üstte 1,6 mm çizilir (yalıtımlı kalın kablo),
  - yanına kurala uyan PARALEL İKİNCİ bir tel eklenir (tek tel koparsa bağlantı kalsın).
Her adımda kaplama yeniden doldurulur; DRC/bağlantı/tel kuralı bozulursa o adım geri alınır.
"""
import sys, os, math, json, subprocess, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import telkural as TK

GUC = os.environ.get('GUC_PEDLER', 'TB1.2,TB2.2,C7.2,U2.3,C2.2,C24.2').split(',')
TM, FM = pcbnew.ToMM, pcbnew.FromMM
V = lambda x, y: pcbnew.VECTOR2I(FM(x), FM(y))
VIA_D, VIA_H, W_TOP = 3.2, 1.3, 1.6


def gnd_zone(b):
    return [z for z in b.Zones() if not z.GetIsRuleArea() and z.GetNetname() == 'GND' and z.IsOnLayer(pcbnew.B_Cu)][0]


def fill(b):
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())


def island_of(b, x, y):
    """GND dolgusunda (x,y)'yi içine alan en küçük dış sınırın sırası"""
    ps = gnd_zone(b).GetFilledPolysList(pcbnew.B_Cu)
    best, ba = None, 1e18
    for i in range(ps.OutlineCount()):
        o = ps.Outline(i)
        if o.PointInside(V(x, y)):
            a = abs(o.Area())
            if a < ba:
                best, ba = i, a
    return best


def on_copper(b, x, y, r):
    ps = gnd_zone(b).GetFilledPolysList(pcbnew.B_Cu)
    for z in b.Zones():   # delik yasak alanları (parça gövdeleri: govde_*)
        if z.GetIsRuleArea() and z.GetDoNotAllowVias():
            o = z.Outline()
            if any(o.Contains(V(x + (r + 0.3) * math.cos(k * math.pi / 4), y + (r + 0.3) * math.sin(k * math.pi / 4))) for k in range(8)) or o.Contains(V(x, y)):
                return False
    return all(ps.Contains(V(x + r * math.cos(k * math.pi / 6), y + r * math.sin(k * math.pi / 6))) for k in range(12)) and ps.Contains(V(x, y))


def drc(P):
    out = P + '.guc.json'
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--schematic-parity', '--format', 'json', '--severity-error', '--severity-warning',
                    '-o', out, P], capture_output=True)
    d = json.load(open(out)); os.remove(out)
    v = [x for x in d['violations'] if not x['type'].startswith('silk') and x['type'] != 'lib_footprint_mismatch']
    return len(v), len(d['unconnected_items']), len(d['schematic_parity'])


def wires(b):
    return [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and t.GetNetname() == 'GND']


def via_at(b, x, y):
    for v in b.GetTracks():
        if v.Type() == pcbnew.PCB_VIA_T and math.hypot(TM(v.GetPosition().x) - x, TM(v.GetPosition().y) - y) < 0.05:
            return v


def power_wires(b):
    """adalar = düğüm, GND telleri = kenar; güç pedli adalar arasındaki yollardaki teller"""
    fill(b)
    pads = {}
    for fp in b.GetFootprints():
        for p in fp.Pads():
            pads[fp.GetReference() + '.' + p.GetNumber()] = p
    gi = set()
    for k in GUC:
        if k in pads:
            p = pads[k]
            gi.add(island_of(b, TM(p.GetPosition().x), TM(p.GetPosition().y)))
    gi.discard(None)
    # alt yüz GND izleriyle birbirine bağlı adalar tek düğüm (birleşim-bul)
    par = {}
    def f(x):
        while par.get(x, x) != x:
            x = par[x]
        return x
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and t.GetNetname() == 'GND':
            u, w = island_of(b, *TK.xy(t.GetStart())), island_of(b, *TK.xy(t.GetEnd()))
            if u is not None and w is not None and f(u) != f(w):
                par[f(u)] = f(w)
    gi = {f(g) for g in gi}
    E = []
    for t in wires(b):
        a, c = TK.xy(t.GetStart()), TK.xy(t.GetEnd())
        u, w = island_of(b, *a), island_of(b, *c)
        E.append((f(u) if u is not None else None, f(w) if w is not None else None, t))
    adj = {}
    for i, (u, w, t) in enumerate(E):
        adj.setdefault(u, []).append((w, i)); adj.setdefault(w, []).append((u, i))
    # güç adalarını birbirine bağlayan en kısa yollar (ağaç olduğundan tek yol)
    use = set()
    gl = sorted(gi)
    for s in gl:
        prev = {s: None}; st = [s]
        while st:
            n = st.pop()
            for (m, i) in adj.get(n, []):
                if m not in prev:
                    prev[m] = (n, i); st.append(m)
        for g in gl:
            if g != s and g in prev:
                n = g
                while prev[n]:
                    n, i = prev[n]; use.add(i)
    return [E[i][2] for i in sorted(use)], gi


YEDEK = []


def ek(d, p1, p2, r1=6.0, r2=12.0):
    """p1 çevresindeki (r1) adadan p2'nin adasına (p2 çevresi r2) kalın tel ekler — dar boğazlı cepler için"""
    P = os.path.join(d, 'amfi_yeni.kicad_pcb')
    b = pcbnew.LoadBoard(P); fill(b)
    base = drc(P)
    i1, i2 = island_of(b, *p1), island_of(b, *p2)
    def grid(isl, ctr, R):
        n = int(R)
        return [q for q in ((round(ctr[0]) + gx, round(ctr[1]) + gy) for gx in range(-n, n + 1) for gy in range(-n, n + 1))
                if math.dist(q, ctr) <= R and on_copper(b, *q, VIA_D / 2 + 0.05) and island_of(b, *q) == isl]
    ga, gc = grid(i1, p1, r1), grid(i2, p2, r2)
    cands = sorted((math.dist(x, y), x, y) for x in ga for y in gc if 2 * VIA_D <= math.dist(x, y) <= TK.TEL_MAX
                   and (not TK.TEL_HV or abs(x[0] - y[0]) < 0.01 or abs(x[1] - y[1]) < 0.01))
    print('ek: aday', len(cands), 'ada', i1, i2)
    for n, (Lq, x, y) in enumerate(cands[:150]):
        if try_wire(P, x, y, base):
            print('ek: kalin tel', [round(v, 2) for v in x], [round(v, 2) for v in y], f'{Lq:.1f} mm')
            return True
    print('ek: bulunamadi'); return False


def try_wire(P, a2, c2, base):
    """kalın tel + iki delik ekle; tel kuralı ve DRC tutarsa True (kart kayıtlı), değilse geri al"""
    bak = open(P).read()
    b2 = pcbnew.LoadBoard(P)
    net = b2.FindNet('GND')
    for q in (a2, c2):
        v = pcbnew.PCB_VIA(b2); v.SetPosition(V(*q)); v.SetWidth(FM(VIA_D)); v.SetDrill(FM(VIA_H)); v.SetNet(net)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); b2.Add(v)
    t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*a2)); t.SetEnd(V(*c2)); t.SetWidth(FM(W_TOP)); t.SetLayer(pcbnew.F_Cu); t.SetNet(net)
    b2.Add(t)
    fill(b2); b2.Save(P)
    rows, bad = TK.check(P)
    r = drc(P)
    if not bad and r[0] <= base[0] and r[1] <= base[1]:
        return True
    open(P, 'w').write(bak)
    return False


def add_thin(P, a, c, base):
    bak = open(P).read()
    b2 = pcbnew.LoadBoard(P); net = b2.FindNet('GND')
    for q in (a, c):
        v = pcbnew.PCB_VIA(b2); v.SetPosition(V(*q)); v.SetWidth(FM(2.6)); v.SetDrill(FM(0.9)); v.SetNet(net)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); b2.Add(v)
    t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(FM(1.0)); t.SetLayer(pcbnew.F_Cu); t.SetNet(net)
    b2.Add(t); fill(b2); b2.Save(P)
    rows, bad = TK.check(P); r = drc(P)
    if not bad and r[0] <= base[0] and r[1] <= base[1]:
        return True
    open(P, 'w').write(bak); return False


def remove_wire(P, a, c):
    """ayrı süreçte (pcbnew Remove sonrası SWIG durumu bozuluyor)"""
    subprocess.run([sys.executable, os.path.abspath(__file__), "rm", P, *map(str, (a[0], a[1], c[0], c[1]))], capture_output=True)


def _remove_wire(P, a, c):
    """ince teli, uç deliklerini, o deliklere ait damlaları ve kaplama içinde kalan alt saplamaları siler (önce topla, sonra sil)"""
    b = pcbnew.LoadBoard(P); fill(b)
    ka, kc = TK.key(a), TK.key(c)
    rm = []
    for t in wires(b):
        if {TK.key(TK.xy(t.GetStart())), TK.key(TK.xy(t.GetEnd()))} == {ka, kc}:
            rm.append(t)
    for q in (a, c):
        for v in b.GetTracks():
            if v.Type() == pcbnew.PCB_VIA_T and math.dist(TK.xy(v.GetPosition()), q) < 0.05:
                rm.append(v)
        for g in b.GetDrawings():
            if g.GetLayer() == pcbnew.B_Cu and g.GetClass() == 'PCB_SHAPE' and g.GetNetname() == 'GND' \
               and math.dist(TK.xy(g.GetBoundingBox().GetCenter()), q) < 3.0:
                rm.append(g)
        for t in b.GetTracks():
            if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and t.GetNetname() == 'GND' and \
               any(math.dist(e, q) < 0.05 for e in (TK.xy(t.GetStart()), TK.xy(t.GetEnd()))) and \
               all(island_of(b, *e) is not None for e in (TK.xy(t.GetStart()), TK.xy(t.GetEnd()))):
                rm.append(t)
    seen = set()
    for o in rm:
        if id(o) in seen:
            continue
        seen.add(id(o))
        try:
            b.Remove(o)
        except Exception:
            pass
    fill(b); b.Save(P)

def main(d):
    P = os.path.join(d, 'amfi_yeni.kicad_pcb')
    b = pcbnew.LoadBoard(P)
    pw, gi = power_wires(b)
    print('guc adalari', sorted(gi), 'guc telleri', len(pw))
    base = drc(P)
    print('baslangic DRC', base)
    jobs = [(TK.xy(t.GetStart()), TK.xy(t.GetEnd())) for t in pw]
    b.Save(P)
    tot = 0
    for (a, c) in jobs:
        b = pcbnew.LoadBoard(P); fill(b)
        ia, ic = island_of(b, *a), island_of(b, *c)
        bak0 = open(P).read()
        remove_wire(P, a, c)    # eski ince tel aramayı engellemesin; gerekirse geri konur
        b = pcbnew.LoadBoard(P); fill(b)
        def grid(isl, ctr):
            pts = []
            for gx in range(-20, 21):
                for gy in range(-20, 21):
                    q = (round(ctr[0]) + gx * 1.0, round(ctr[1]) + gy * 1.0)
                    if on_copper(b, *q, VIA_D / 2 + 0.05) and island_of(b, *q) == isl:
                        pts.append(q)
            return pts
        ga, gc = grid(ia, a), grid(ic, c)
        cands = []
        for a2 in ga:
            for c2 in gc:
                Lq = math.dist(a2, c2)
                if TK.TEL_HV and abs(a2[0] - c2[0]) > 0.01 and abs(a2[1] - c2[1]) > 0.01:
                    continue
                if 2 * VIA_D <= Lq <= TK.TEL_MAX and min(math.dist(a2, a), math.dist(a2, c), math.dist(c2, a), math.dist(c2, c)) >= VIA_D + 1.0:
                    cands.append((Lq, a2, c2))
        cands.sort()
        print('baglanti', a, c, 'aday', len(cands))
        got = []
        tried = 0
        for Lq, a2, c2 in cands:
            if any(min(math.dist(a2, g[0]), math.dist(a2, g[1]), math.dist(c2, g[0]), math.dist(c2, g[1])) < VIA_D + 1.0 for g in got):
                continue
            if any(TK.seg_seg(a2, c2, g[0], g[1]) < 2.0 for g in got):
                continue
            tried += 1
            if tried > 300:
                break
            if try_wire(P, a2, c2, base):
                got.append((a2, c2)); print('  kalin tel', [round(x, 2) for x in a2], [round(x, 2) for x in c2], f'{Lq:.1f} mm')
                if len(got) == 2:
                    break
        if not got:
            open(P, 'w').write(bak0); print('  kalin tel bulunamadi, eski ince tel yerinde')
        elif len(got) == 1:
            if add_thin(P, a, c, base):
                YEDEK.append(a + c); print('  eski ince tel yedek olarak geri kondu')
            else:
                print('  eski ince tel kurala uymadigindan geri konmadi (tek kalin tel)')
        else:
            print('  eski ince tel kaldirildi')
        tot += len(got)
    print('guctel bitti, kalin tel', tot, '/', 2 * len(jobs))
    json.dump({'yedek_ince': YEDEK}, open(os.path.join(d, 'guctel.json'), 'w'))


if __name__ == '__main__':
    if sys.argv[1] == 'rm':
        f = [float(x) for x in sys.argv[3:7]]
        _remove_wire(sys.argv[2], (f[0], f[1]), (f[2], f[3]))
    elif sys.argv[1] == 'ek':
        f = [float(x) for x in sys.argv[3:7]]
        ek(sys.argv[2], (f[0], f[1]), (f[2], f[3]), *(float(x) for x in sys.argv[7:9]))
    else:
        main(sys.argv[1])
