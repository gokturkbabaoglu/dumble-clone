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
    E = []
    for t in wires(b):
        a, c = TK.xy(t.GetStart()), TK.xy(t.GetEnd())
        E.append((island_of(b, *a), island_of(b, *c), t))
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


def main(d):
    P = os.path.join(d, 'amfi_yeni.kicad_pcb')
    b = pcbnew.LoadBoard(P)
    pw, gi = power_wires(b)
    print('guc adalari', sorted(gi), 'guc telleri', len(pw))
    base = drc(P)
    print('baslangic DRC', base)
    jobs = [(TK.xy(t.GetStart()), TK.xy(t.GetEnd())) for t in pw]
    b.Save(P)
    done = []
    for (a, c) in jobs:
        # 1) delik ve tel kalınlığı
        b = pcbnew.LoadBoard(P)
        bak = open(P).read()
        for q in (a, c):
            v = via_at(b, *q)
            if v:
                v.SetWidth(FM(VIA_D)); v.SetDrill(FM(VIA_H))
        for t in wires(b):
            if {TK.key(TK.xy(t.GetStart())), TK.key(TK.xy(t.GetEnd()))} == {TK.key(a), TK.key(c)}:
                t.SetWidth(FM(W_TOP))
        fill(b); b.Save(P)
        r = drc(P)
        if r[0] > base[0] or r[1] > base[1]:
            open(P, 'w').write(bak); print('kalinlastirma geri alindi', a, c, r)
        else:
            print('guc teli', a, c, 'Ø3,2/1,3', r)
        # 2) paralel ikinci tel
        b = pcbnew.LoadBoard(P); fill(b)
        ia, ic = island_of(b, *a), island_of(b, *c)
        L = math.dist(a, c); ux, uy = (c[0] - a[0]) / L, (c[1] - a[1]) / L; nx, ny = -uy, ux
        cands = []
        for dd in (4.0, -4.0, 4.5, -4.5, 5.0, -5.0, 6.0, -6.0, 7.0, -7.0, 8.0, -8.0, 9.0, -9.0, 10.0, -10.0):
            for s0 in (0.0, 1.0, -1.0, 2.0, -2.0):
                for s1 in (0.0, 1.0, -1.0, 2.0, -2.0):
                    a2 = (a[0] + nx * dd + ux * s0, a[1] + ny * dd + uy * s0)
                    c2 = (c[0] + nx * dd + ux * s1, c[1] + ny * dd + uy * s1)
                    if math.dist(a2, c2) <= TK.TEL_MAX and math.dist(a2, c2) >= 2 * VIA_D:
                        cands.append((abs(dd) + 0.3 * (abs(s0) + abs(s1)), a2, c2))
        # paralel aday yoksa: iki adada 1 mm ızgara noktaları, her yönde düz tel
        bb = gnd_zone(b).GetFilledPolysList(pcbnew.B_Cu)
        def grid(isl, ctr):
            pts = []
            for gx in range(-20, 21):
                for gy in range(-20, 21):
                    q = (ctr[0] + gx, ctr[1] + gy)
                    if on_copper(b, *q, VIA_D / 2 + 0.05) and island_of(b, *q) == isl:
                        pts.append(q)
            return pts
        ga, gc = grid(ia, a), grid(ic, c)
        for a2 in ga:
            for c2 in gc:
                Lq = math.dist(a2, c2)
                sep = min(TK.seg_seg(a2, c2, a, c), 99)
                if 2 * VIA_D <= Lq <= TK.TEL_MAX and sep >= 3.0:
                    cands.append((20 + Lq + 0.2 * abs(sep - 5), a2, c2))
        cands.sort()
        ok = False
        tried = 0
        for _, a2, c2 in cands:
            if not (on_copper(b, *a2, VIA_D / 2 + 0.05) and on_copper(b, *c2, VIA_D / 2 + 0.05)):
                continue
            if island_of(b, *a2) != ia or island_of(b, *c2) != ic:
                continue
            tried += 1
            if tried > 60:
                break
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
                print('paralel tel eklendi', [round(x, 2) for x in a2], [round(x, 2) for x in c2], f'{math.dist(a2, c2):.1f} mm', r)
                ok = True; done.append((a2, c2)); b = pcbnew.LoadBoard(P); fill(b)
                break
            open(P, 'w').write(bak)
        if not ok:
            print('paralel tel bulunamadi', a, c)
    print('guctel bitti, paralel', len(done), '/', len(jobs))


if __name__ == '__main__':
    main(sys.argv[1])
