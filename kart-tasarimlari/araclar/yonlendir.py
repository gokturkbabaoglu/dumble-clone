#!/usr/bin/env python3
"""Freerouting ile yönlendirme taraması.

Kullanım:
  yonlendir.py export KLASOR            -> route/base.dsn
  yonlendir.py run KLASOR COST1,COST2.. [gecis] [paralel] -> route/c<cost>.ses (paralel)
  yonlendir.py import KLASOR SES_DOSYASI CIKTI.kicad_pcb

- Pedler yalnız alt yüzde (B.Cu): ev kartında delikler kaplamasız.
- Üst yüz (F.Cu) = atlama teli; TOP_COST ile pahalı yapılır.
"""
import json, math, os, re, subprocess, sys, concurrent.futures as cf

FR_JAVA = os.path.expanduser('~/.local/share/freerouting/jre25/bin/java')
FR_JAR = os.path.expanduser('~/.local/share/freerouting/freerouting-2.6.0.jar')
NAME = 'amfi_yeni'
SEED = int(os.environ.get('FR_SEED', '1'))
ROUTE_CLR = int(os.environ.get('ROUTE_CLR', '800'))


GND_STUBS = [('U2', '3', 0, 11.0)]  # (ref, pin, dx, dy mm)
for _e in os.environ.get('EXTRA_STUBS', '').split(';'):
    if _e.count(':') == 3:
        _r, _n, _x, _y = _e.split(':'); GND_STUBS.append((_r, _n, float(_x), float(_y)))
if os.environ.get('GND_STUB', '1') == '0':   # elle yerleşimde U2 GND saplaması yok
    GND_STUBS.clear()
STUB_W = 2.5 if os.environ.get('SABIT', '0') == '1' else 2.0


def export(d):
    import pcbnew
    rd = os.path.join(d, 'route'); os.makedirs(rd, exist_ok=True)
    bos = os.path.join(d, NAME + '_bos.kicad_pcb')
    ikinci = os.environ.get('IKINCI', '0') == '1'   # ikinci geçiş: mevcut kart, izler sabit (fix), yalnız eksikler
    if ikinci:
        b = pcbnew.LoadBoard(os.path.join(d, NAME + '.kicad_pcb'))
        for tr in b.GetTracks():
            tr.SetLocked(True)
    else:
        b = pcbnew.LoadBoard(bos if os.path.exists(bos) else os.path.join(d, NAME + '.kicad_pcb'))
    dsn = os.path.join(rd, 'base.dsn')
    pcbnew.ExportSpecctraDSN(b, dsn)
    t = open(dsn, encoding='utf-8').read()
    if ikinci:
        t = re.sub(r'\n\s*\(plane GND \(polygon[^)]*\)\)', '', t)
        GND_STUBS.clear()
    # pin padstack'lerinden F.Cu şekillerini sil (via padstack'i kalsın)
    out, i = [], 0
    for m in re.finditer(r'\(padstack "([^"]+)"(.*?)\n    \)', t, re.S):
        name, body = m.group(1), m.group(2)
        if not name.startswith('Via'):
            body2 = re.sub(r'\n\s*\(shape \((?:circle|rect|polygon|path) F\.Cu[^\n]*', '', body)
            out.append(t[i:m.start(2)] + body2)
            i = m.end(2)
    out.append(t[i:])
    t = ''.join(out)
    # kenar şeridi: Freerouting kenara açıklık bırakmıyor; 0,3 mm yasak şerit + 0,8 açıklık = 1,1 mm
    m = re.search(r'\(boundary\s*\(path pcb 0\s+([-\d\s]+)\)', t)
    nums = [int(v) for v in m.group(1).split()]
    xs, ys = nums[0::2], nums[1::2]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    band = 300
    rects = [(x0, y0, x1, y0 + band), (x0, y1 - band, x1, y1), (x0, y0, x0 + band, y1), (x1 - band, y0, x1, y1)]
    ko = ''
    for lay in ('F.Cu', 'B.Cu'):
        for (a, b2, c, e) in rects:
            ko += f'    (keepout "kenar" (polygon {lay} 0  {a} {b2}  {c} {b2}  {c} {e}  {a} {e}  {a} {b2}))\n'
    # GND çıkış saplamaları: sıkışık GND pinlerinden (U2.3) kaplamaya giden yol yönlendirmeden önce ayrılır
    for (ref, num, dx, dy) in GND_STUBS:
        fp = b.FindFootprintByReference(ref)
        if fp is None:
            continue
        for pd in fp.Pads():
            if pd.GetNumber() == num:
                x, y = pcbnew.ToMM(pd.GetPosition().x), pcbnew.ToMM(pd.GetPosition().y)
                # boyu: başka ağın pedine (yarıçap + 0,8 + iz/2) yaklaşmadan en çok |d|
                full = math.hypot(dx, dy); ux, uy = dx / full, dy / full
                Lok = 0.0
                for k in range(int(full * 2) + 1):
                    L = k / 2.0; px, py = x + ux * L, y + uy * L
                    bad = False
                    for op in b.GetPads():
                        if op.GetNetname() == pd.GetNetname():
                            continue
                        bb = op.GetBoundingBox()
                        ex = max(pcbnew.ToMM(bb.GetLeft()) - px, 0, px - pcbnew.ToMM(bb.GetRight()))
                        ey = max(pcbnew.ToMM(bb.GetTop()) - py, 0, py - pcbnew.ToMM(bb.GetBottom()))
                        if math.hypot(ex, ey) < 0.8 + STUB_W / 2 + 0.1:
                            bad = True; break
                    if bad:
                        break
                    Lok = L
                dx, dy = ux * Lok, uy * Lok
                json.dump([ref, num, dx, dy], open(os.path.join(rd, 'sap_%s_%s.json' % (ref, num)), 'w'))
                hw = STUB_W / 2
                xa, xb = sorted((x - hw, x + dx + hw)) if dx else (x - hw, x + hw)
                ya, yb = sorted((y, y + dy)) if dy else (y - hw, y + hw)
                X = lambda v: int(round(v * 1000)); Y = lambda v: int(round(-v * 1000))
                ko += f'    (keepout "gnd_sap" (polygon B.Cu 0  {X(xa)} {Y(ya)}  {X(xb)} {Y(ya)}  {X(xb)} {Y(yb)}  {X(xa)} {Y(yb)}  {X(xa)} {Y(ya)}))\n'
    # KANAL: "REF.PIN-REF.PIN;..." iki ped arası düz alt yüz koridoru yönlendirmede boş bırakılır (sonra tamamla bakırla bağlar)
    for kn in [k for k in os.environ.get('KANAL', '').split(';') if '-' in k]:
        (r1, n1), (r2, n2) = [e.split('.') for e in kn.split('-')]
        pp = []
        for r_, n_ in ((r1, n1), (r2, n2)):
            fp = b.FindFootprintByReference(r_)
            pd = [q for q in fp.Pads() if q.GetNumber() == n_][0]
            pp.append((pcbnew.ToMM(pd.GetPosition().x), pcbnew.ToMM(pd.GetPosition().y), max(pcbnew.ToMM(pd.GetSize(pcbnew.B_Cu).x), pcbnew.ToMM(pd.GetSize(pcbnew.B_Cu).y)) / 2))
        (xa, ya, ra), (xb, yb, rb) = pp
        L = math.hypot(xb - xa, yb - ya); ux, uy = (xb - xa) / L, (yb - ya) / L; nx, ny = -uy, ux
        hw = 1.25 if os.environ.get('SABIT', '0') == '1' else 1.0   # iz yarısı (v12-final: 2,5 mm güç izi)
        xa, ya = xa + ux * ra, ya + uy * ra; xb, yb = xb - ux * rb, yb - uy * rb
        X = lambda v: int(round(v * 1000)); Y = lambda v: int(round(-v * 1000))
        pts = [(xa + nx * hw, ya + ny * hw), (xb + nx * hw, yb + ny * hw), (xb - nx * hw, yb - ny * hw), (xa - nx * hw, ya - ny * hw)]
        ko += '    (keepout "kanal" (polygon B.Cu 0  ' + '  '.join(f'{X(px)} {Y(py)}' for px, py in pts + pts[:1]) + '))\n'
    t = t.replace('    (keepout', ko + '    (keepout', 1)
    # KACIS: "REF:PIN:dx:dy;..." pinden sabit kaçış izi (Freerouting ucuna bağlanır; al'da karta eklenir)
    kac = []
    for e_ in [x for x in os.environ.get('KACIS', '').split(';') if x.count(':') == 3]:
        r_, n_, dx_, dy_ = e_.split(':')
        fp = b.FindFootprintByReference(r_)
        pd = [q for q in fp.Pads() if q.GetNumber() == n_][0] if fp else None
        if pd is None:
            continue
        x, y = pcbnew.ToMM(pd.GetPosition().x), pcbnew.ToMM(pd.GetPosition().y)
        w_ = 2.5 if pd.GetNetname() in ('/V12', '/V2', '/V3', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)',
                                        'Net-(C25-Pad2)', 'Net-(TB2-Pin_1)') else 2.0
        kac.append([r_, n_, x, y, x + float(dx_), y + float(dy_), w_])
        X = lambda v: int(round(v * 1000)); Y = lambda v: int(round(-v * 1000))
        t = t.replace('  (wiring\n', '  (wiring\n    (wire (path B.Cu %d  %d %d  %d %d)(net "%s")(type fix))\n'
                      % (int(w_ * 1000), X(x), Y(y), X(x + float(dx_)), Y(y + float(dy_)), pd.GetNetname()), 1)
    # KACIS2: "REF:PIN:T:dx,dy|dx,dy|...;..." oval ped ucundan (ilk parça yönünde merkezden T mm) başlayan çok parçalı sabit kaçış
    for e_ in [x for x in os.environ.get('KACIS2', '').split(';') if x.count(':') == 3]:
        r_, n_, T_, path_ = e_.split(':')
        fp = b.FindFootprintByReference(r_)
        pd = [q for q in fp.Pads() if q.GetNumber() == n_][0] if fp else None
        if pd is None:
            continue
        x, y = pcbnew.ToMM(pd.GetPosition().x), pcbnew.ToMM(pd.GetPosition().y)
        rel = [tuple(float(v) for v in q.split(',')) for q in path_.split('|')]
        L0 = math.hypot(*rel[0]); pts = [(x + rel[0][0] * float(T_) / L0, y + rel[0][1] * float(T_) / L0)] + [(x + q[0], y + q[1]) for q in rel]
        w_ = 2.0   # oval ped girişi (U1.6'ya giren /V2 son parçası da 2,0: kullanıcı istisnası)
        X = lambda v: int(round(v * 1000)); Y = lambda v: int(round(-v * 1000))
        for (pa, pb) in zip(pts, pts[1:]):
            kac.append([r_, n_, pa[0], pa[1], pb[0], pb[1], w_])
            t = t.replace('  (wiring\n', '  (wiring\n    (wire (path B.Cu %d  %d %d  %d %d)(net "%s")(type fix))\n'
                          % (int(w_ * 1000), X(pa[0]), Y(pa[1]), X(pb[0]), Y(pb[1]), pd.GetNetname()), 1)
    # YOL: "REF.PIN>REF.PIN:W:YBUS;..." sabit L yol (A -> (A.x,YBUS) -> (B.x,YBUS) -> B), genişlik W (ör. geri besleme kolu)
    for e_ in [x for x in os.environ.get('YOL', '').split(';') if '>' in x]:
        ab, w_, yb = e_.split(':'); w_ = float(w_); yb = float(yb)
        pts = []
        for rp in ab.split('>'):
            r_, n_ = rp.split('.')
            fp = b.FindFootprintByReference(r_)
            pd = [q for q in fp.Pads() if q.GetNumber() == n_][0]
            pts.append((pcbnew.ToMM(pd.GetPosition().x), pcbnew.ToMM(pd.GetPosition().y), pd.GetNetname()))
        (xa, ya, na), (xb, yb2, nb) = pts
        poly = [(xa, ya), (xa, yb), (xb, yb), (xb, yb2)]
        X = lambda v: int(round(v * 1000)); Y = lambda v: int(round(-v * 1000))
        for (p0, p1) in zip(poly, poly[1:]):
            if math.dist(p0, p1) < 0.01:
                continue
            kac.append(['YOL', na, p0[0], p0[1], p1[0], p1[1], w_])
            t = t.replace('  (wiring\n', '  (wiring\n    (wire (path B.Cu %d  %d %d  %d %d)(net "%s")(type fix))\n'
                          % (int(w_ * 1000), X(p0[0]), Y(p0[1]), X(p1[0]), Y(p1[1]), na), 1)
    json.dump(kac, open(os.path.join(rd, 'kacis.json'), 'w'))
    # net sınıfı açıklığı KiCad'de 0,3 (istisna kuralı çalışsın diye); asıl kural 0,8 mm DRU'da
    t = re.sub(r'\(clearance 300\)', '(clearance %d)' % ROUTE_CLR, t)
    guc = [x for x in os.environ.get('GUC_GND', '').split(',') if x]
    if guc:
        # Güç GND'si: yalnız bu pedler GND ağında kalır, YALNIZ alt yüzde (tel yok) yönlendirilir; kalan GND kaplamaya
        pins = ' '.join(x.replace('.', '-') for x in guc)
        t, n = re.subn(r'\(net GND\n\s*\(pins[^)]*\)', '(net GND\n      (pins ' + pins + ')', t)
        t = re.sub(r'(\(class [^\n]*?) GND( |\n)', r'\1\2', t)
        t = t.replace('    (class kicad_default', '''    (class GucGnd GND
      (circuit
        (use_via "Via[0-1]_2600:900_um")
        (use_layer B.Cu)
      )
      (rule
        (width 2000)
        (clearance %d)
      )
    )
    (class kicad_default''' % ROUTE_CLR, 1)
        print('guc GND alt yuz:', pins, n)
    elif os.environ.get('NO_GND', '1') == '1':
        # GND yönlendirilmez: alt yüz kaplaması bağlar, kalan adalara tel
        t = re.sub(r'\n\s*\(net GND\n\s*\(pins[^)]*\)\n\s*\)', '', t)
        t = re.sub(r'(\(class [^\n]*?) GND( |\n)', r'\1\2', t)
    # Freerouting 2.6.0: kesirli yerleşim koordinatı (ör. C7 -38691.636) DrillPageArray'de
    # NegativeArraySizeException ile bütün yönlendirmeyi düşürüyor (01.12) -> tam µm'ye yuvarla
    t = re.sub(r'\(place (\S+) (-?[\d.]+) (-?[\d.]+)',
               lambda m: '(place %s %d %d' % (m.group(1), round(float(m.group(2))), round(float(m.group(3)))), t)
    open(dsn, 'w', encoding='utf-8').write(t)
    print('dsn:', dsn)


def make_variant(d, cost):
    rd = os.path.join(d, 'route')
    t = open(os.path.join(rd, 'base.dsn'), encoding='utf-8').read()
    VIAS = 'on' if os.environ.get('TOP', '0') == '1' else 'off'
    ar = f"""    (autoroute_settings
      (fanout off)
      (autoroute on)
      (postroute on)
      (vias {VIAS})
      (via_costs {int(cost * 25)})
      (plane_via_costs 5)
      (start_ripup_costs {int(cost * 25)})
      (start_pass_no 1)
      (layer_rule F.Cu
        (active {VIAS})
        (preferred_direction horizontal)
        (preferred_direction_trace_costs {cost})
        (against_preferred_direction_trace_costs {cost * 1.2:.2f})
      )
      (layer_rule B.Cu
        (active on)
        (preferred_direction vertical)
        (preferred_direction_trace_costs 1.0)
        (against_preferred_direction_trace_costs 1.0)
      )
    )
"""
    t = t.replace('    (boundary', ar + '    (boundary', 1)
    fn = os.path.join(rd, f'c{cost}.dsn')
    open(fn, 'w', encoding='utf-8').write(t)
    return fn


def run_one(d, cost, passes, threads):
    dsn = make_variant(d, cost)
    ses = dsn[:-4] + '.ses'
    log = dsn[:-4] + '.log'
    cmd = [FR_JAVA, '-Xmx900m', '-jar', FR_JAR, '-de', dsn, '-do', ses, '--gui.enabled=false',
           '--router.fanout.enabled=false', '--router.automatic_neckdown=' + os.environ.get('NECKDOWN', 'false'),
           '--router.neck_width_um=' + os.environ.get('NECK_UM', '2000'), '--router.copper_to_edge_clearance_um=1000',
           f'--router.item_order_seed={SEED + int(cost * 7)}',
           f'--router.autorouter.max_passes={passes}', '--router.autorouter.stagnation_pass_limit=80', '--router.optimizer.max_passes=2', '-mt', str(threads)]
    with open(log, 'w') as lf:
        subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT, timeout=5400)
    return cost, ses if os.path.exists(ses) else None


def run(d, costs, passes=150, par=4):
    threads = max(1, 11 // par)
    with cf.ThreadPoolExecutor(par) as ex:
        for cost, ses in ex.map(lambda c: run_one(d, c, passes, threads), costs):
            print('bitti', cost, ses, flush=True)


def do_import(d, ses, out):
    import pcbnew
    b = pcbnew.LoadBoard(os.path.join(d, NAME + '.kicad_pcb'))
    ok = pcbnew.ImportSpecctraSES(b, ses)
    b.Save(out)
    print('import', ok, out)


if __name__ == '__main__':
    cmd, d = sys.argv[1], sys.argv[2]
    if cmd == 'export':
        export(d)
    elif cmd == 'run':
        costs = [float(x) for x in sys.argv[3].split(',')]
        run(d, costs, int(sys.argv[4]) if len(sys.argv) > 4 else 150, int(sys.argv[5]) if len(sys.argv) > 5 else 4)
    elif cmd == 'import':
        do_import(d, sys.argv[3], sys.argv[4])
