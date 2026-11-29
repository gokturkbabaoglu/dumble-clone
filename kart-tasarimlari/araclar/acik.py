"""acik.py KLASOR : DRC'nin bağlantısız bıraktığı sinyal uçlarını kurala uyan tek düz telle kapatır.
Her bağlantısız çift için iki kümenin (bağlı bakır grubu) bakırı üzerinde delik adayları örneklenir
(alt yüz iz ekseni, ped halkası); 2*Ø..TEL_MAX aralığındaki en kısa adaylar sırayla denenir.
Deneme: iki delik (Ø2,6/0,9) + üstte 1,0 mm tel; tel kuralı (telkural) ve DRC kötüleşmezse kalır.
GND kaplama adası kopuklukları guctel.ek / ince tel ile ayrıca ele alınır (burada atlanır)."""
import sys, os, math, json, subprocess, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import telkural as TK

TM, FM = pcbnew.ToMM, pcbnew.FromMM
V = lambda x, y: pcbnew.VECTOR2I(FM(x), FM(y))
VD, VH, W = 2.6, 0.9, 1.0
IZ_MAX = float(os.environ.get('ACIK_IZ', '15'))
DENEME = int(os.environ.get('ACIK_DENEME', '120'))


def drc(P):
    out = P + '.acik.json'
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--schematic-parity', '--format', 'json', '--severity-error', '--severity-warning',
                    '-o', out, P], capture_output=True)
    d = json.load(open(out)); os.remove(out)
    v = [x for x in d['violations'] if not x['type'].startswith('silk') and x['type'] != 'lib_footprint_mismatch']
    keys = sorted(x['type'] + ''.join(f"{i['pos']['x']:.2f},{i['pos']['y']:.2f}" for i in x['items']) for x in v)
    return len(v), len(d['unconnected_items']), len(d['schematic_parity']), d['unconnected_items'], keys


def iyi(r, base):
    """yeni ihlal yok (eski ihlallerin alt kümesi), bağlantısız azaldı, eşleşme bozulmadı"""
    old = list(base[4])
    for k in r[4]:
        if k in old:
            old.remove(k)
        else:
            return False
    if r[0] < base[0] and r[1] <= base[1] and r[2] <= base[2]:
        return True   # ihlal azaldı, bağlantı bozulmadı
    return r[1] < base[1] and r[2] <= base[2]


def items_by_uuid(b):
    m = {}
    for t in b.GetTracks():
        m[t.m_Uuid.AsString()] = t
    for p in b.GetPads():
        m[p.m_Uuid.AsString()] = p
    for g in b.GetDrawings():   # damla çokgenleri
        if g.GetClass() == 'PCB_SHAPE' and g.IsOnCopperLayer():
            m[g.m_Uuid.AsString()] = g
    return m


def samples(b, items):
    pts = []
    for it in items:
        if it.Type() == pcbnew.PCB_TRACE_T and it.GetLayer() == pcbnew.B_Cu:
            a, c = it.GetStart(), it.GetEnd()
            ax, ay, cx, cy = TM(a.x), TM(a.y), TM(c.x), TM(c.y)
            L = math.hypot(cx - ax, cy - ay); n = max(1, int(L / 0.5))
            pts += [(ax + (cx - ax) * k / n, ay + (cy - ay) * k / n) for k in range(n + 1)]
        elif it.Type() in (pcbnew.PCB_PAD_T, pcbnew.PCB_VIA_T):
            p = it.GetPosition(); px, py = TM(p.x), TM(p.y)
            if it.Type() == pcbnew.PCB_PAD_T:
                s = it.GetSize(pcbnew.B_Cu) if hasattr(it, 'GetSize') else it.GetSize()
                r = min(TM(s.x), TM(s.y)) / 2
            else:
                r = TM(it.GetWidth()) / 2
            rr = r + VD / 2 - 0.4          # delik halkası pedle en az 0,4 mm örtüşsün
            if rr < 1.6 + VH / 2:          # delikler arasi en az ~1,6 mm
                rr = max(rr, 1.6 + VH / 2)
            pts += [(px + rr * math.cos(k * math.pi / 8), py + rr * math.sin(k * math.pi / 8)) for k in range(16)]
    return pts


def cluster(b, it):
    c = b.GetConnectivity()
    if it.Type() == pcbnew.PCB_SHAPE_T:   # damla: dokunduğu pedin kümesi
        bb = it.GetBoundingBox()
        for p in b.GetPads():
            if p.GetNetname() == it.GetNetname() and bb.Intersects(p.GetBoundingBox()):
                it = p; break
    out = [it] + list(c.GetConnectedItems(it))
    return [x for x in out if x.Type() in (pcbnew.PCB_TRACE_T, pcbnew.PCB_PAD_T, pcbnew.PCB_VIA_T)]


def try_wire(P, net, a, c, base, sa=None, sc=None):
    bak = open(P).read()
    b2 = pcbnew.LoadBoard(P); n = b2.FindNet(net)
    for q in (a, c):
        v = pcbnew.PCB_VIA(b2); v.SetPosition(V(*q)); v.SetWidth(FM(VD)); v.SetDrill(FM(VH)); v.SetNet(n)
        v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu); b2.Add(v)
    t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(FM(W)); t.SetLayer(pcbnew.F_Cu); t.SetNet(n)
    b2.Add(t)
    for q, s in ((a, sa), (c, sc)):
        if s:
            t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*q)); t.SetEnd(V(*s)); t.SetWidth(FM(2.5 if (SABIT and net in GUC_AG) else 2.0)); t.SetLayer(pcbnew.B_Cu); t.SetNet(n); b2.Add(t)
    pcbnew.ZONE_FILLER(b2).Fill(b2.Zones()); b2.Save(P)
    rows, bad = TK.check(P); r = drc(P)
    if not bad and iyi(r, base):
        return r
    open(P, 'w').write(bak); return None


def anchors(items):
    """doğrudan alt yüz izi için uç noktaları: ped merkezleri + alt yüz iz uçları"""
    pts = []
    for it in items:
        if it.Type() == pcbnew.PCB_PAD_T:
            p = it.GetPosition(); pts.append((TM(p.x), TM(p.y)))
        elif it.Type() == pcbnew.PCB_TRACE_T and it.GetLayer() == pcbnew.B_Cu:
            a, c = it.GetStart(), it.GetEnd()
            ax, ay, cx, cy = TM(a.x), TM(a.y), TM(c.x), TM(c.y)
            n = max(1, int(math.hypot(cx - ax, cy - ay)))
            pts += [(ax + (cx - ax) * k / n, ay + (cy - ay) * k / n) for k in range(n + 1)]
    return pts


def try_track(P, net, a, c, w, base):
    bak = open(P).read()
    b2 = pcbnew.LoadBoard(P); n = b2.FindNet(net)
    t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(FM(w)); t.SetLayer(pcbnew.B_Cu); t.SetNet(n)
    b2.Add(t); pcbnew.ZONE_FILLER(b2).Fill(b2.Zones()); b2.Save(P)
    r = drc(P)
    if iyi(r, base):
        return r
    open(P, 'w').write(bak); return None


def loose_vias(b, items):
    """kümede alt yüzde hiçbir şeye değmeyen (boşta) tel deliği ve ona bağlı üst tel"""
    out = []
    bt = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu]
    for v in items:
        if v.Type() != pcbnew.PCB_VIA_T:
            continue
        q = (TM(v.GetPosition().x), TM(v.GetPosition().y))
        if any(math.dist(q, (TM(e.x), TM(e.y))) < 0.05 for t in bt for e in (t.GetStart(), t.GetEnd())):
            continue
        if any(p.HitTest(v.GetPosition()) for p in b.GetPads()):
            continue
        for t in items:
            if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
                e = [(TM(t.GetStart().x), TM(t.GetStart().y)), (TM(t.GetEnd().x), TM(t.GetEnd().y))]
                if math.dist(e[0], q) < 0.05:
                    out.append((q, e[1]))
                elif math.dist(e[1], q) < 0.05:
                    out.append((q, e[0]))
    return out


def keepout_ok(b, x, y, r=VD / 2 + 0.3):
    for z in b.Zones():
        if z.GetIsRuleArea() and z.GetDoNotAllowVias():
            o = z.Outline()
            if o.Contains(V(x, y)) or any(o.Contains(V(x + r * math.cos(k * math.pi / 4), y + r * math.sin(k * math.pi / 4))) for k in range(8)):
                return False
    return True


def free_spot(b, net, x, y):
    """başka ağın bakırına delik + 0,8 mm sığar mı (kaba ön eleme; kesin karar DRC'de)"""
    need = VD / 2 + 0.8
    for p in b.GetPads():
        if p.GetNetname() != net:
            pp = p.GetPosition(); s = p.GetSize(pcbnew.B_Cu)
            if math.dist((x, y), (TM(pp.x), TM(pp.y))) < need + max(TM(s.x), TM(s.y)) / 2:
                return False
    for t in b.GetTracks():
        if t.GetNetname() != net and t.Type() == pcbnew.PCB_TRACE_T:
            a, c = t.GetStart(), t.GetEnd()
            if TK.seg_pt(TM(a.x), TM(a.y), TM(c.x), TM(c.y), x, y) < need + TM(t.GetWidth()) / 2:
                return False
    return True


_OBS = {}


def stub_free(b, net, g, pc, w=2.0):
    """g→ped alt izi başka ağ bakırına 0,8 mm'den yaklaşmıyor mu (kaba)"""
    key = (id(b), net)
    if key not in _OBS:
        segs, pads = [], []
        for t in b.GetTracks():
            if t.GetNetname() != net and t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu:
                segs.append(((TM(t.GetStart().x), TM(t.GetStart().y)), (TM(t.GetEnd().x), TM(t.GetEnd().y)), TM(t.GetWidth())))
        for p in b.GetPads():
            if p.GetNetname() != net:
                s = p.GetSize(pcbnew.B_Cu)
                pads.append(((TM(p.GetPosition().x), TM(p.GetPosition().y)), max(TM(s.x), TM(s.y)) / 2))
        _OBS[key] = (segs, pads)
    segs, pads = _OBS[key]
    for a, c, tw in segs:
        if TK.seg_seg(g, pc, a, c) < w / 2 + tw / 2 + 0.8:
            return False
    for q, r in pads:
        if TK.seg_pt(g[0], g[1], pc[0], pc[1], q[0], q[1]) < w / 2 + r + 0.8:
            return False
    return True


def stub_spots(b, net, items):
    """ped gövde yasak alanındaysa: pedin 2,5–7 mm çevresinde serbest delik yeri + pede düz alt iz"""
    out = []
    for it in items:
        if it.Type() != pcbnew.PCB_PAD_T:
            continue
        p = it.GetPosition(); px, py = TM(p.x), TM(p.y)
        for gx in range(-14, 15):
            for gy in range(-14, 15):
                x, y = px + gx * 0.5, py + gy * 0.5
                if 2.5 <= math.dist((x, y), (px, py)) <= 7 and keepout_ok(b, x, y) and free_spot(b, net, x, y) \
                   and stub_free(b, net, (x, y), (px, py)):
                    out.append(((x, y), (px, py)))
    return out


def try_move(P, q, fixed, y, base, stub=None, net=None):
    """boşta deliği (ve telin o ucunu) y'ye taşı; stub verilirse y'den pede alt iz ekle"""
    bak = open(P).read()
    b2 = pcbnew.LoadBoard(P)
    for t in b2.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T and math.dist((TM(t.GetPosition().x), TM(t.GetPosition().y)), q) < 0.05:
            t.SetPosition(V(*y))
        elif t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
            if math.dist((TM(t.GetStart().x), TM(t.GetStart().y)), q) < 0.05:
                t.SetStart(V(*y))
            elif math.dist((TM(t.GetEnd().x), TM(t.GetEnd().y)), q) < 0.05:
                t.SetEnd(V(*y))
    if stub:   # taşımadan SONRA ekle (ucu q'ya denk gelebilir)
        t = pcbnew.PCB_TRACK(b2); t.SetStart(V(*y)); t.SetEnd(V(*stub)); t.SetWidth(FM(2.0)); t.SetLayer(pcbnew.B_Cu)
        t.SetNet(b2.FindNet(net)); b2.Add(t)
    pcbnew.ZONE_FILLER(b2).Fill(b2.Zones()); b2.Save(P)
    rows, bad = TK.check(P); r = drc(P)
    if not bad and iyi(r, base):
        return r
    open(P, 'w').write(bak); return None


def _rm_wire(P, q1, q2):
    """teli, uç deliklerini ve yalnız o deliğe giden (ucu ped merkezi olmayan) alt izleri sil — ayrı süreçte çağrılır"""
    b = pcbnew.LoadBoard(P)
    padc = [(TM(p.GetPosition().x), TM(p.GetPosition().y)) for p in b.GetPads()]
    ispad = lambda q: any(math.dist(q, c) < 0.05 for c in padc)
    rm = []
    for t in b.GetTracks():
        e = [(TM(t.GetStart().x), TM(t.GetStart().y)), (TM(t.GetEnd().x), TM(t.GetEnd().y))]
        if t.Type() == pcbnew.PCB_VIA_T:
            if any(math.dist(e[0], q) < 0.05 for q in (q1, q2)):
                rm.append(t)
        elif t.GetLayer() == pcbnew.F_Cu:
            if any(math.dist(e[0], q) < 0.05 for q in (q1, q2)) and any(math.dist(e[1], q) < 0.05 for q in (q1, q2)):
                rm.append(t)
        else:
            for q in (q1, q2):
                if not ispad(q) and any(math.dist(x, q) < 0.05 for x in e):
                    rm.append(t)
    nets = {o.GetNetname() for o in rm}
    for g in b.GetDrawings():   # damlalar (alt yüz çokgenleri) — yalnız ped olmayan uçlarda
        if g.GetLayer() == pcbnew.B_Cu and g.GetClass() == 'PCB_SHAPE' and g.GetNetname() in nets:
            c = g.GetBoundingBox().GetCenter()
            if any(not ispad(q) and math.dist((TM(c.x), TM(c.y)), q) < 3.0 for q in (q1, q2)):
                rm.append(g)
    seen = set()
    for o in rm:
        if id(o) in seen:
            continue
        seen.add(id(o))
        b.Remove(o)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(P)


def rm_wire(P, q1, q2):
    subprocess.run([sys.executable, os.path.abspath(__file__), 'rm', P, *map(str, (*q1, *q2))], capture_output=True)


def ust_uste(P, base):
    """ped deliğine oturmuş tel deliğini (holes_co_located) pedin yanına taşı, pede alt iz ile bağla"""
    out = P + '.uu.json'
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '--severity-warning', '-o', out, P], capture_output=True)
    d = json.load(open(out)); os.remove(out)
    qs = {(round(x['items'][0]['pos']['x'], 4), round(x['items'][0]['pos']['y'], 4)) for x in d['violations'] if x['type'] == 'holes_co_located'}
    for q in qs:
        b = pcbnew.LoadBoard(P)
        pad = [p for p in b.GetPads() if math.dist((TM(p.GetPosition().x), TM(p.GetPosition().y)), q) < 0.05]
        if not pad:
            continue
        pad, net = pad[0], pad[0].GetNetname()
        fx = None
        for t in b.GetTracks():
            if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
                e = [(TM(t.GetStart().x), TM(t.GetStart().y)), (TM(t.GetEnd().x), TM(t.GetEnd().y))]
                if math.dist(e[0], q) < 0.05: fx = e[1]
                elif math.dist(e[1], q) < 0.05: fx = e[0]
        if fx is None:
            continue
        sp = sorted((math.dist(q, g), g, pc) for g, pc in stub_spots(b, net, [pad]) if 2 * VD <= math.dist(fx, g) <= TK.TEL_MAX - 0.1)
        print(f'acik: ust uste delik {net} {q} aday {len(sp)}')
        for L, g, pc in sp[:DENEME]:
            r = try_move(P, q, fx, g, base, pc, net)
            if r:
                print(f'acik: delik pedin yanina {[round(v,2) for v in g]}; ihlal {r[0]}')
                base = r; break
        else:
            bak = open(P).read()
            rm_wire(P, q, fx)
            r = drc(P)
            print(f'acik: tel silindi {fx} -> {q}; ihlal/bag {r[:2]} (yeniden aranacak)')
            if r[0] < base[0]:
                base = r
            else:
                open(P, 'w').write(bak)
    return base


SABIT = os.environ.get('SABIT', '0') == '1'
GUC_AG = {'/V12', '/V2', '/V3', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)',
          'Net-(C25-Pad2)', 'Net-(TB2-Pin_1)', 'Net-(J2-PadS)'}


def _snap(L, G=0.5):
    """yatay/dikey tel için adayları ızgaraya oturt: (nokta, saplama) — saplama yoksa asıl nokta saplama olur"""
    out = {}
    for x, s in L:
        q = (round(x[0] / G) * G, round(x[1] / G) * G)
        if q not in out:
            out[q] = (q, s if s is not None else (x if math.dist(x, q) > 1e-6 else None))
    return list(out.values())


def _hv(x, y):
    return abs(x[0] - y[0]) < 0.01 or abs(x[1] - y[1]) < 0.01


def main(d):
    P = os.path.join(d, 'amfi_yeni.kicad_pcb')
    base = drc(P)
    base = ust_uste(P, base)
    print('acik: basta ihlal/bag/esleme', base[:3])
    tried = set()
    while base[1]:
        b = pcbnew.LoadBoard(P); m = items_by_uuid(b)
        done = False
        for u in base[3]:
            its = [m.get(i.get('uuid')) for i in u['items']]
            if any(x is None for x in its):
                continue
            net = its[0].GetNetname()
            if net == 'GND' or (net, tuple(sorted(i['uuid'] for i in u['items']))) in tried:
                continue
            tried.add((net, tuple(sorted(i['uuid'] for i in u['items']))))
            A, B = cluster(b, its[0]), cluster(b, its[1])
            ida = {x.m_Uuid.AsString() for x in A}
            B = [x for x in B if x.m_Uuid.AsString() not in ida]
            dc = sorted((math.dist(x, y), x, y) for x in anchors(A) for y in anchors(B) if math.dist(x, y) <= IZ_MAX)
            for L, x, y in dc[:40]:
                for w in (((2.5,) if net in GUC_AG else (2.0,)) if SABIT else (2.0, 1.5)):
                    r = try_track(P, net, x, y, w, base)
                    if r:
                        print(f'acik: alt iz {net} {w} mm {[round(v,2) for v in x]} -> {[round(v,2) for v in y]} {L:.1f} mm; kalan bag {r[1]}')
                        base = r; done = True
                        break
                if done:
                    break
            if done:
                break
            for X, Y in ((A, B), (B, A)):
                for q, fixed in loose_vias(b, X):
                    sy = samples(b, Y)
                    if TK.TEL_HV:   # öteki uçla aynı hizaya oturt (0,4 mm içindekiler)
                        sy = [(fixed[0], y[1]) if abs(y[0] - fixed[0]) < 0.4 else (y[0], fixed[1]) for y in sy
                              if abs(y[0] - fixed[0]) < 0.4 or abs(y[1] - fixed[1]) < 0.4]
                    ys = sorted((math.dist(q, y), y) for y in sy if 2 * VD <= math.dist(fixed, y) <= TK.TEL_MAX - 0.1)
                    for L, y in ys[:DENEME // 2]:
                        r = try_move(P, q, fixed, y, base)
                        if r:
                            print(f'acik: bosta delik tasindi {net} {[round(v,2) for v in q]} -> {[round(v,2) for v in y]}; kalan bag {r[1]}')
                            base = r; done = True
                            break
                    if done:
                        break
                    sp = sorted((math.dist(fixed, g), g, pc) for g, pc in stub_spots(b, net, Y) if 2 * VD <= math.dist(fixed, g) <= TK.TEL_MAX - 0.1
                                and (not TK.TEL_HV or _hv(fixed, g)))
                    print(f'acik: saplamali aday {len(sp)}')
                    for L, g, pc in sp[:DENEME]:
                        r = try_move(P, q, fixed, g, base, pc, net)
                        if r:
                            print(f'acik: bosta delik saplamayla {net} {[round(v,2) for v in q]} -> {[round(v,2) for v in g]} -> ped {pc}; kalan bag {r[1]}')
                            base = r; done = True
                            break
                    if done:
                        break
                if done:
                    break
            if done:
                break
            pa = [(x, None) for x in samples(b, A)] + stub_spots(b, net, A)
            pb = [(y, None) for y in samples(b, B)] + stub_spots(b, net, B)
            if TK.TEL_HV:
                pa, pb = _snap(pa), _snap(pb)
            cands = sorted(((math.dist(x, y), x, y, sx, sy) for x, sx in pa for y, sy in pb if 2 * VD <= math.dist(x, y) <= TK.TEL_MAX - 0.1
                            and (not TK.TEL_HV or _hv(x, y))), key=lambda c: (c[0], c[3] is not None, c[4] is not None))
            print(f'acik: {net} kume {len(A)}/{len(B)} aday {len(cands)}', f'en kisa {cands[0][0]:.1f}' if cands else '')
            seen = []
            k = 0
            for L, x, y, sx, sy in cands:
                if any(math.dist(x, s[0]) < 0.7 and math.dist(y, s[1]) < 0.7 for s in seen):
                    continue
                seen.append((x, y)); k += 1
                if k > DENEME:
                    break
                r = try_wire(P, net, x, y, base, sx, sy)
                if r:
                    print(f'acik: tel {net} {[round(v,2) for v in x]} -> {[round(v,2) for v in y]} {L:.1f} mm; kalan bag {r[1]}')
                    base = r; done = True
                    break
            if done:
                break
        if not done:
            break
    print('acik: sonda ihlal/bag/esleme', base[:3])
    return base[1]


if __name__ == '__main__':
    if sys.argv[1] == 'rm':
        f = [float(x) for x in sys.argv[3:7]]
        _rm_wire(sys.argv[2], (f[0], f[1]), (f[2], f[3]))
    else:
        sys.exit(main(sys.argv[1]))
