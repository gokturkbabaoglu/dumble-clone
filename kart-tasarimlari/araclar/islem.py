#!/usr/bin/env python3
"""Yönlendirme sonrası işlemler (her biri ayrı süreç olarak çağrılır).

  islem.py al KLASOR SES          SES'i boş karta (amfi_yeni_bos.kicad_pcb) uygula -> amfi_yeni.kicad_pcb
  islem.py teller KLASOR          üst yüz izlerini düz atlama tellerine çevir, boş geçişleri sil
  islem.py genislet KLASOR        alt yüz izlerini sığdığı kadar kalınlaştır
  islem.py kaplama KLASOR         GND kaplaması
  islem.py istatistik KLASOR      iz genişliği dağılımı, tel listesi -> istatistik.json
"""
import json, math, os, sys
import pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import seg_pt, seg_seg, seg_poly, bbox_pts, bbox_overlap, point_in_poly

NAME = 'amfi_yeni'
MM, TM = pcbnew.FromMM, pcbnew.ToMM
EDGE_CLR = 1.0
JUMPER_W = 1.0           # telin kartta çizilen genişliği (zil teli + yalıtım ≈ 1 mm)
POWER = {'/V12', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)',
         'Net-(C25-Pad2)', 'Net-(TB2-Pin_1)', 'Net-(J2-PadS)'}
SABIT = os.environ.get('SABIT', '0') == '1'      # v12-final: sabit iz 2,0 / 2,5, yalnız yatay-dikey tel
TEL_HV = SABIT or os.environ.get('TEL_HV', '0') == '1'
if SABIT:
    POWER |= {'/V2', '/V3'}
    POWER.discard('Net-(J2-PadS)')   # kulaklık dönüşü (R28/R29) hoparlör yolu değil: 2,0


def net_w(net):
    """sabit iz genişliği: güç 2,5, diğerleri 2,0"""
    return 2.5 if net in POWER else 2.0


def hv(a, c, tol=0.02):
    return abs(a[0] - c[0]) < tol or abs(a[1] - c[1]) < tol


def P(d):
    return os.path.join(d, NAME + '.kicad_pcb')


def load(d):
    return pcbnew.LoadBoard(P(d))


def xy(v):
    return (TM(v.x), TM(v.y))


def pad_poly(pad, layer=pcbnew.B_Cu):
    ps = pad.GetEffectivePolygon(layer, pcbnew.ERROR_INSIDE)
    o = ps.Outline(0)
    return [xy(o.CPoint(i)) for i in range(o.PointCount())]


def edge_box(b):
    bb = b.GetBoardEdgesBoundingBox()
    return (TM(bb.GetLeft()) + 0.05, TM(bb.GetTop()) + 0.05, TM(bb.GetRight()) - 0.05, TM(bb.GetBottom()) - 0.05)


def rule_area_polys(b):
    out = []
    for z in b.Zones():
        if z.GetIsRuleArea() and z.GetDoNotAllowTracks():
            o = z.Outline().Outline(0)
            out.append((z.GetZoneName(), [xy(o.CPoint(i)) for i in range(o.PointCount())]))
    return out


# ---------------------------------------------------------------- al
def cmd_al(d, ses):
    # boş kartı ana dosyanın üstüne kopyala; proje (.kicad_pro) ayarları korunur
    import shutil
    shutil.copy(os.path.join(d, NAME + '_bos.kicad_pcb'), P(d))
    b = load(d)
    ok = pcbnew.ImportSpecctraSES(b, ses)
    # GND saplamaları (yonlendir.GND_STUBS ile aynı)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from yonlendir import GND_STUBS, STUB_W
    for (ref, num, dx, dy) in GND_STUBS:
        sj = os.path.join(os.path.dirname(os.path.abspath(ses)), 'sap_%s_%s.json' % (ref, num))
        if os.path.exists(sj):
            _, _, dx, dy = json.load(open(sj))
        if math.hypot(dx, dy) < 1.0:
            continue
        fp = b.FindFootprintByReference(ref)
        for pd in (fp.Pads() if fp else []):
            if pd.GetNumber() == num:
                q = pd.GetPosition()
                t = pcbnew.PCB_TRACK(b); t.SetStart(q); t.SetEnd(pcbnew.VECTOR2I(q.x + MM(dx), q.y + MM(dy)))
                t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(STUB_W)); t.SetNet(pd.GetNet()); t.SetLocked(True); b.Add(t)
    kj = os.path.join(os.path.dirname(os.path.abspath(ses)), 'kacis.json')
    if os.path.exists(kj):
        for r_, n_, x0_, y0_, x1_, y1_, w_ in json.load(open(kj)):
            if r_ == 'YOL':   # sabit yol: kilitli (sabitle/ovalucu dokunmaz; genişlik istisnası README'de)
                ni = b.FindNet(n_); lock = True
            else:
                fp = b.FindFootprintByReference(r_)
                ni = [q for q in fp.Pads() if q.GetNumber() == n_][0].GetNet(); lock = False
            t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(x0_), MM(y0_))); t.SetEnd(pcbnew.VECTOR2I(MM(x1_), MM(y1_)))
            t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(w_)); t.SetNet(ni); t.SetLocked(lock); b.Add(t)
    # T birleşimi: bir izin ucu aynı ağdaki başka bir izin ORTASINA düşüyorsa o izi böl (KiCad yalnız uçlardan bağlar)
    trs = [x for x in b.GetTracks() if x.Type() == pcbnew.PCB_TRACE_T]
    nsplit = 0
    for e_t in trs:
        for E in (xy(e_t.GetStart()), xy(e_t.GetEnd())):
            for s_t in trs:
                if s_t is e_t or s_t.GetNetname() != e_t.GetNetname() or s_t.GetLayer() != e_t.GetLayer():
                    continue
                a_, c_ = xy(s_t.GetStart()), xy(s_t.GetEnd())
                if min(math.dist(E, a_), math.dist(E, c_)) < 0.01:
                    continue
                if seg_pt(*a_, *c_, *E) < 0.01:
                    n_t = pcbnew.PCB_TRACK(b); n_t.SetStart(pcbnew.VECTOR2I(MM(E[0]), MM(E[1]))); n_t.SetEnd(s_t.GetEnd())
                    n_t.SetLayer(s_t.GetLayer()); n_t.SetWidth(s_t.GetWidth()); n_t.SetNet(s_t.GetNet()); n_t.SetLocked(s_t.IsLocked()); b.Add(n_t)
                    s_t.SetEnd(pcbnew.VECTOR2I(MM(E[0]), MM(E[1])))
                    trs.append(n_t); nsplit += 1
                    break
    # kırıntılar
    for t in list(b.GetTracks()):
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLength() < MM(0.01):
            b.Remove(t)
    b.Save(P(d))
    print('al', ok, 'T bolme', nsplit)


# ---------------------------------------------------------------- teller
def cmd_teller(d):
    b = load(d)
    tracks = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T]
    vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
    top = [t for t in tracks if t.GetLayer() == pcbnew.F_Cu]
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    # bileşenler
    adj = {}
    for i, t in enumerate(top):
        for p in (key(xy(t.GetStart())), key(xy(t.GetEnd()))):
            adj.setdefault(p, []).append(i)
    seen, comps = set(), []
    for i in range(len(top)):
        if i in seen:
            continue
        st, comp = [i], []
        seen.add(i)
        while st:
            j = st.pop(); comp.append(j)
            for p in (key(xy(top[j].GetStart())), key(xy(top[j].GetEnd()))):
                for k in adj[p]:
                    if k not in seen:
                        seen.add(k); st.append(k)
        comps.append(comp)
    viapos = {key(xy(v.GetPosition())): v for v in vias}
    areas = rule_area_polys(b)
    pads = [(p, pad_poly(p, pcbnew.F_Cu)) for p in b.GetPads()]
    lines = []   # (a, b, net)
    plan = []
    for comp in comps:
        cnt = {}
        for j in comp:
            for p in (key(xy(top[j].GetStart())), key(xy(top[j].GetEnd()))):
                cnt[p] = cnt.get(p, 0) + 1
        ends = [p for p, c in cnt.items() if c == 1]
        net = top[comp[0]].GetNetname()
        plan.append((comp, ends, net))
    # önce düz çizgi adaylarını topla, sonra birbirleriyle kontrol
    result = []
    for comp, ends, net in plan:
        straight = None
        if len(ends) == 2:
            a, c = ends
            okk = (not TEL_HV) or hv(a, c)
            for nm, poly in areas:
                if seg_poly(a, c, poly) < JUMPER_W / 2 + 0.05:
                    okk = False; break
            if okk:
                for p, poly in pads:
                    if seg_poly(a, c, poly) < 0.8 + JUMPER_W / 2:
                        okk = False; break
            if okk:
                for v in vias:
                    vp = xy(v.GetPosition())
                    if key(vp) in (a, c):
                        continue
                    if seg_pt(*a, *c, *vp) < TM(v.GetWidth(pcbnew.F_Cu)) / 2 + 0.8 + JUMPER_W / 2:
                        okk = False; break
            if okk:
                straight = (a, c)
        result.append((comp, ends, net, straight))
    # düz teller arası ve kalan kıvrık tellerle kesişme kontrolü
    final_lines = []
    for comp, ends, net, straight in result:
        if straight:
            final_lines.append((straight, net, comp, True))
        else:
            for j in comp:
                final_lines.append(((xy(top[j].GetStart()), xy(top[j].GetEnd())), net, [j], False))
    bad = set()
    for i in range(len(final_lines)):
        for k in range(i + 1, len(final_lines)):
            (a, c), n1, c1, s1 = final_lines[i]
            (e, f), n2, c2, s2 = final_lines[k]
            if c1 is c2:
                continue
            if seg_seg(a, c, e, f) < 0.8 + JUMPER_W:
                if s1: bad.add(i)
                if s2: bad.add(k)
    nstraight = nbent = 0
    to_remove, to_add = [], []
    for i, ((a, c), net, comp, s) in enumerate(final_lines):
        if s and i not in bad:
            to_remove += [top[j] for j in comp]
            to_add.append((a, c, top[comp[0]].GetNet()))
            nstraight += 1
    nbent = sum(1 for comp, ends, net, st in result) - nstraight
    # gövde (yasak bölge) üstünden geçen kıvrık teller: sil, tamamla yeniden bağlasın
    nkill = 0
    straight_comps = {id(comp) for (a, c), net, comp, s in [final_lines[i] for i in range(len(final_lines)) if final_lines[i][3] and i not in bad]}
    for comp, ends, net, st in result:
        if id(comp) in straight_comps:
            continue
        hit = False
        for j in comp:
            a, c = xy(top[j].GetStart()), xy(top[j].GetEnd())
            if any(seg_poly(a, c, poly) < JUMPER_W / 2 + 0.05 for nm, poly in areas):
                hit = True; break
        if hit:
            to_remove += [top[j] for j in comp]; nkill += 1
    for t in to_remove:
        b.Remove(t)
    for a, c, netinfo in to_add:
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(MM(a[0]), MM(a[1])))
        t.SetEnd(pcbnew.VECTOR2I(MM(c[0]), MM(c[1])))
        t.SetLayer(pcbnew.F_Cu)
        t.SetWidth(MM(JUMPER_W))
        t.SetNet(netinfo)
        b.Add(t)
    # kalan üst izlerin genişliği
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
            t.SetWidth(MM(JUMPER_W))
    # üstte hiçbir ize bağlanmayan geçişler
    topends = set()
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
            topends.add(key(xy(t.GetStart()))); topends.add(key(xy(t.GetEnd())))
    dead = [v for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T and key(xy(v.GetPosition())) not in topends]
    for v in dead:
        b.Remove(v)
    b.Save(P(d))
    print(f'teller: {len(result)} tel, {nstraight} duz, {nbent} kivrik ({nkill} govde ustu silindi), {len(dead)} bos gecis silindi')


# ---------------------------------------------------------------- genislet
class Obs:
    __slots__ = ('kind', 'net', 'a', 'b', 'w', 'poly', 'bb', 'ref')


def build_obstacles(b, layer):
    obs = []
    for p in b.GetPads():
        if not p.IsOnLayer(layer):
            continue
        o = Obs(); o.kind = 'pad'; o.net = p.GetNetname(); o.poly = pad_poly(p, layer)
        o.bb = bbox_pts(o.poly); o.ref = p; obs.append(o)
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_VIA_T:
            o = Obs(); o.kind = 'via'; o.net = t.GetNetname(); o.a = xy(t.GetPosition()); o.b = o.a
            o.w = TM(t.GetWidth(pcbnew.F_Cu)); r = o.w / 2
            o.bb = (o.a[0] - r, o.a[1] - r, o.a[0] + r, o.a[1] + r); o.ref = t; obs.append(o)
        elif t.GetLayer() == layer:
            o = Obs(); o.kind = 'trk'; o.net = t.GetNetname(); o.a = xy(t.GetStart()); o.b = xy(t.GetEnd())
            o.w = TM(t.GetWidth()); o.bb = bbox_pts([o.a, o.b], o.w / 2); o.ref = t; obs.append(o)
    return obs


def clearance_ok(a, c, w, net, obs, clr, edge, skip=None):
    r = w / 2
    bb = bbox_pts([a, c], r + clr + 0.01)
    x0, y0, x1, y1 = edge
    for p in (a, c):
        if p[0] - r < x0 + EDGE_CLR or p[0] + r > x1 - EDGE_CLR or p[1] - r < y0 + EDGE_CLR or p[1] + r > y1 - EDGE_CLR:
            return False
    for o in obs:
        if o is skip or o.net == net or not bbox_overlap(bb, o.bb):
            continue
        if o.kind == 'pad':
            if seg_poly(a, c, o.poly) < r + clr:
                return False
        else:
            if seg_seg(a, c, o.a, o.b) < r + o.w / 2 + clr:
                return False
    return True


def cmd_genislet(d):
    b = load(d)
    edge = edge_box(b)
    obs = build_obstacles(b, pcbnew.B_Cu)
    trk = [o for o in obs if o.kind == 'trk']

    def maxw(o):
        if o.net in POWER:
            return 3.0
        return 2.5

    def order(o):
        return (0 if o.net in POWER else (2 if o.net == 'GND' else 1), -math.dist(o.a, o.b))

    trk.sort(key=order)
    steps = [3.0, 2.5, 2.2, 2.0, 1.8, 1.6, 1.5]
    for clr in (1.0, 0.8):
        for o in trk:
            for w in steps:
                if w > maxw(o) or w <= o.w + 1e-6:
                    continue
                if clearance_ok(o.a, o.b, w, o.net, obs, clr, edge, o):
                    o.w = w
                    o.bb = bbox_pts([o.a, o.b], w / 2)
                    break
    # dar kalan uzun izleri böl: uçlarda 2,5 mm dar, orta kalın
    new_tracks = []
    for o in list(trk):
        L = math.dist(o.a, o.b)
        if o.w >= 2.0 - 1e-6 or L < 7.0:
            continue
        ux, uy = (o.b[0] - o.a[0]) / L, (o.b[1] - o.a[1]) / L
        m1 = (o.a[0] + ux * 2.5, o.a[1] + uy * 2.5)
        m2 = (o.b[0] - ux * 2.5, o.b[1] - uy * 2.5)
        best = o.w
        for w in steps:
            if w <= o.w or w > maxw(o):
                continue
            if clearance_ok(m1, m2, w, o.net, obs, 0.8, edge, o):
                best = w
                break
        if best > o.w:
            new_tracks.append((o, m1, m2, best))
    for o, m1, m2, w in new_tracks:
        # orta parça eklenir (üst üste binen aynı ağ izi bağlantıyı bozmaz); uç parçalar kısaltılır
        for (p, q, ww) in ((o.a, m1, o.w), (m1, m2, w), (m2, o.b, o.w)):
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pcbnew.VECTOR2I(MM(p[0]), MM(p[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(q[0]), MM(q[1])))
            t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(ww)); t.SetNet(o.ref.GetNet())
            b.Add(t)
    for o, *_ in new_tracks:
        b.Remove(o.ref)
    for o in trk:
        if not any(o is n[0] for n in new_tracks):
            o.ref.SetWidth(MM(o.w))
    b.Save(P(d))
    print(f'genislet: {len(trk)} iz, {len(new_tracks)} bolundu')


def cmd_genislet2(d):
    """Ağ başına TEK TİP genişlik (boğum yok): ağın tüm alt yüz izleri aynı genişliğe çıkarılır.
    Güç ağları 3,0 / 2,5, diğerleri 2,5 / 2,0 denenir; önce 1,0 mm, sonra 0,8 mm boşlukla.
    Hiçbiri tümüne sığmazsa her iz ayrı ayrı ağın taban genişliğine (2,0) kadar çıkarılır."""
    b = load(d)
    edge = edge_box(b)
    obs = build_obstacles(b, pcbnew.B_Cu)
    bynet = {}
    for o in obs:
        if o.kind == 'trk' and o.net != 'GND' and not o.ref.IsLocked():
            bynet.setdefault(o.net, []).append(o)
    out = {}
    for net in sorted(bynet, key=lambda n: (0 if n in POWER else 1, n)):
        ts = bynet[net]
        ws = [3.0, 2.5, 2.0] if net in POWER else [2.5, 2.0]
        done = None
        for clr in (1.0, 0.8):
            for w in ws:
                if all(clearance_ok(o.a, o.b, w, net, obs, clr, edge, o) for o in ts):
                    done = w; break
            if done:
                break
        if done:
            for o in ts:
                o.w = done; o.bb = bbox_pts([o.a, o.b], done / 2); o.ref.SetWidth(MM(done))
            out[net] = done
        else:
            base = 2.5 if net in POWER else 2.0
            for o in ts:
                if o.w > base + 1e-6:   # tabandan kalın parçalar tabana iner (tek görünüm)
                    o.w = base; o.bb = bbox_pts([o.a, o.b], base / 2); o.ref.SetWidth(MM(base))
                    continue
                for w in (base, 2.2, 2.0, 1.8):
                    if w <= o.w + 1e-6:
                        break
                    if clearance_ok(o.a, o.b, w, net, obs, 0.8, edge, o):
                        o.w = w; o.bb = bbox_pts([o.a, o.b], w / 2); o.ref.SetWidth(MM(w)); break
            out[net] = 'karisik ' + ','.join(sorted({str(round(o.w, 1)) for o in ts}))
    b.Save(P(d))
    print('genislet2:', sum(1 for v in out.values() if not isinstance(v, str)), 'tek tip,',
          {k: v for k, v in out.items() if isinstance(v, str)})


def cmd_ovalucu(d):
    """v12-final: 2,54 mm aralıklı oval pedlerde (U1, TR1, D2) iz pede UZUN UCUNDAN girer.
    Freerouting'in pede yaklaşırken daralttığı / merkeze giden son parçalar sökülür, yerine ped ucunda
    (merkezden 1,6 mm) biten 2,0 mm iz konur: düz ya da önce eksen hizasına gelip eksen boyunca giren (2 parça).
    Uygun yol yoksa eski parçalar yerinde kalır (raporlanır)."""
    b = load(d)
    edge = edge_box(b)
    obs = build_obstacles(b, pcbnew.B_Cu)
    R_SOK = float(os.environ.get('OVAL_R', '7.0'))
    OVAL_REFS = os.environ.get('OVAL_REFS', 'U1,TR1,D2,U2').split(',')
    tr = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and not t.IsLocked()]
    def ends_at(q):
        k = (round(q[0], 3), round(q[1], 3))
        return [t for t in tr if (round(xy(t.GetStart())[0], 3), round(xy(t.GetStart())[1], 3)) == k or
                (round(xy(t.GetEnd())[0], 3), round(xy(t.GetEnd())[1], 3)) == k]
    vias = {(round(xy(v.GetPosition())[0], 3), round(xy(v.GetPosition())[1], 3)) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T}
    allpads = list(b.GetPads())
    ok_n, fail = 0, []
    removed = set()
    for p in allpads:
        fp = p.GetParentFootprint()
        if fp.GetReference() not in OVAL_REFS or p.GetNetname() in ('GND', '') or p.GetNetname().startswith('unconnected'):
            continue
        c = xy(p.GetPosition())
        bb = p.GetBoundingBox()
        u = (1.0, 0.0) if bb.GetWidth() > bb.GetHeight() else (0.0, 1.0)
        net = p.GetNetname()
        EW = 2.0 if fp.GetReference() in ('U1', 'TR1', 'D2') else net_w(net)   # giriş genişliği
        TIP = max(TM(bb.GetWidth()), TM(bb.GetHeight())) / 2 - 0.2
        for t0 in [t for t in tr if t.GetNetname() == net and id(t) not in removed and (p.HitTest(t.GetStart()) or p.HitTest(t.GetEnd()))]:
            if id(t0) in removed:
                continue
            # zinciri yürü
            a0, b0 = xy(t0.GetStart()), xy(t0.GetEnd())
            near_s = math.dist(a0, c) <= math.dist(b0, c)   # pede bakan uç: merkeze yakın olan
            cur = b0 if near_s else a0
            chain = [t0]
            split = None
            while math.dist(cur, c) < R_SOK:
                k = (round(cur[0], 3), round(cur[1], 3))
                if k in vias:
                    break
                if any(q.HitTest(pcbnew.VECTOR2I(MM(cur[0]), MM(cur[1]))) for q in allpads if q is not p):
                    break
                nx = [t for t in ends_at(cur) if t not in chain]
                if len(nx) != 1:
                    break
                t1 = nx[0]
                s1, e1 = xy(t1.GetStart()), xy(t1.GetEnd())
                far = e1 if math.dist(s1, cur) < 1e-3 else s1
                if math.dist(far, c) > R_SOK + 0.5:
                    # parça sınırı aşıyor: R_SOK noktasında böl (kalan kısım yerinde kalır)
                    lo, hi = 0.0, 1.0
                    for _ in range(30):
                        mid = (lo + hi) / 2
                        X = (cur[0] + (far[0] - cur[0]) * mid, cur[1] + (far[1] - cur[1]) * mid)
                        if math.dist(X, c) < R_SOK:
                            lo = mid
                        else:
                            hi = mid
                    X = (round(cur[0] + (far[0] - cur[0]) * hi, 4), round(cur[1] + (far[1] - cur[1]) * hi, 4))
                    split = (t1, X, far)
                    cur = X
                    break
                chain.append(t1)
                cur = far
            Q = cur
            # daralmamış ve zaten uçtan giren tek parça: dokunma
            skip = {id(t) for t in chain}
            obs2 = [o for o in obs if not (o.kind == 'trk' and o.ref in chain)]
            OVR = fp.GetReference() in ('U1', 'TR1', 'D2')
            def entry_ok(P_, F_):
                """oval ped kuralı: iz eksen boyunca dışarıdan gelir ve ped UCUNDA biter"""
                if not OVR:
                    return True
                dx_, dy_ = P_[0] - c[0], P_[1] - c[1]
                proj = dx_ * u[0] + dy_ * u[1]; perp = abs(dx_ * u[1] - dy_ * u[0])
                vx, vy = P_[0] - F_[0], P_[1] - F_[1]; Lv = math.hypot(vx, vy)
                if Lv < 1e-6:
                    return False
                cosd = (vx * u[0] + vy * u[1]) / Lv
                return abs(proj) >= 1.4 and perp <= 0.25 and abs(cosd) >= 0.86 and cosd * proj < 0
            P0 = a0 if near_s else b0; F0 = b0 if near_s else a0
            w_ok = entry_ok(P0, F0) and all(TM(t.GetWidth()) >= EW - 1e-6 for t in chain) and \
                all(clearance_ok(xy(t.GetStart()), xy(t.GetEnd()), TM(t.GetWidth()), net, obs2, 0.8, edge) for t in chain)
            if w_ok:
                continue
            # 1) pedden başlayan dar kuyruk: sonrası geniş iz ve birleşim noktası ped içindeyse kuyruğu sil;
            #    değilse geniş izin ucunu kendi doğrultusunda ped içine uzat
            nar = []
            jp = None
            pos = a0 if near_s else b0
            for t in chain:
                s_, e_ = xy(t.GetStart()), xy(t.GetEnd())
                far = e_ if math.dist(s_, pos) < 1e-3 else s_
                if TM(t.GetWidth()) < EW - 1e-6:
                    nar.append(t); pos = far
                else:
                    jp = (t, pos, far); break
            if nar and jp:
                W, J, F = jp
                inside = lambda q: p.HitTest(pcbnew.VECTOR2I(MM(q[0]), MM(q[1])))
                newJ = None
                if inside(J):
                    newJ = J
                else:
                    dx, dy = J[0] - F[0], J[1] - F[1]; Lw = math.hypot(dx, dy)
                    if Lw > 1e-6:
                        ux_, uy_ = dx / Lw, dy / Lw
                        sk = {id(W)} | {id(x) for x in nar}
                        o3 = [o for o in obs if not (o.kind == 'trk' and (o.ref in nar or o.ref == W))]
                        for k in range(1, 31):
                            q = (J[0] + ux_ * 0.1 * k, J[1] + uy_ * 0.1 * k)
                            if inside(q):
                                if clearance_ok(F, q, TM(W.GetWidth()), net, o3, 0.8, edge):
                                    newJ = q
                                break
                if newJ is not None and not entry_ok(newJ, F):
                    newJ = None   # kısayol oval ped kuralına uymuyor: yeniden çiz
                if newJ is not None:
                    for x in nar:
                        removed.add(id(x)); b.Remove(x)
                    obs = [o for o in obs if not (o.kind == 'trk' and o.ref in nar)]
                    if newJ != J:
                        if math.dist(xy(W.GetStart()), J) < 1e-3:
                            W.SetStart(pcbnew.VECTOR2I(MM(newJ[0]), MM(newJ[1])))
                        else:
                            W.SetEnd(pcbnew.VECTOR2I(MM(newJ[0]), MM(newJ[1])))
                        for o in obs:
                            if o.kind == 'trk' and o.ref == W:
                                o.a, o.b = xy(W.GetStart()), xy(W.GetEnd()); o.bb = bbox_pts([o.a, o.b], o.w / 2)
                    ok_n += 1
                    continue
            best = None
            for s in (1, -1):
                T = (c[0] + s * TIP * u[0], c[1] + s * TIP * u[1])
                paths = [[Q, T]]
                for kk in [x * 0.5 for x in range(2, 16)]:
                    M = (T[0] + s * kk * u[0], T[1] + s * kk * u[1])
                    paths.append([Q, M, T])
                    # L: Q -> eksen hizası -> M -> T
                    paths.append([Q, (M[0], Q[1]), M, T])
                    paths.append([Q, (Q[0], M[1]), M, T])
                for pts in paths:
                    Ltot = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
                    if best and Ltot >= best[0]:
                        continue
                    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1) if math.dist(pts[i], pts[i + 1]) > 1e-3]
                    # son parça eksen boyunca (ya da eksene en çok 30 derece) girmeli
                    a_, c_ = segs[-1]
                    vx, vy = c_[0] - a_[0], c_[1] - a_[1]; L_ = math.hypot(vx, vy)
                    if L_ < 1e-6 or abs(vx * u[0] + vy * u[1]) / L_ < 0.86:
                        continue
                    if all(clearance_ok(x, y, EW, net, obs2, 0.8, edge) for x, y in segs):
                        best = (Ltot, segs)
            if not best:
                fail.append(f'{fp.GetReference()}.{p.GetNumber()}'); continue
            ni = p.GetNet()
            for t in chain:
                removed.add(id(t)); b.Remove(t)
            obs = obs2
            if split:
                st_, X_, far_ = split
                st_.SetStart(pcbnew.VECTOR2I(MM(X_[0]), MM(X_[1]))); st_.SetEnd(pcbnew.VECTOR2I(MM(far_[0]), MM(far_[1])))
                for o in obs:
                    if o.kind == 'trk' and o.ref == st_:
                        o.a, o.b = X_, far_; o.bb = bbox_pts([o.a, o.b], o.w / 2)
            for x, y in best[1]:
                nt = pcbnew.PCB_TRACK(b); nt.SetStart(pcbnew.VECTOR2I(MM(x[0]), MM(x[1]))); nt.SetEnd(pcbnew.VECTOR2I(MM(y[0]), MM(y[1])))
                nt.SetLayer(pcbnew.B_Cu); nt.SetWidth(MM(EW)); nt.SetNet(ni); b.Add(nt)
                o = Obs(); o.kind = 'trk'; o.net = net; o.a = x; o.b = y; o.w = EW; o.bb = bbox_pts([x, y], EW / 2); o.ref = nt; obs.append(o)
            ok_n += 1
    b.Save(P(d))
    print(f'ovalucu: {ok_n} giris duzeltildi, basarisiz {fail}')


def cmd_sabitle(d):
    """v12-final: her alt yüz izi ağının sabit genişliğine (güç 2,5 / sinyal 2,0) getirilir.
    Kalın olan inceltilir; ince olan (Freerouting boğumu) sığıyorsa genişletilir, sığmıyorsa raporlanır.
    İstisna: V2'nin U1.6 pedine değen son parçası 2,0 kalır."""
    b = load(d)
    edge = edge_box(b)
    obs = build_obstacles(b, pcbnew.B_Cu)
    u16 = None
    for p in b.GetPads():
        if p.GetParentFootprint().GetReference() == 'U1' and p.GetNumber() == '6':
            u16 = p
    def at_u16(o):
        return u16 is not None and o.net == '/V2' and any(u16.HitTest(pcbnew.VECTOR2I(MM(q[0]), MM(q[1]))) for q in (o.a, o.b))
    dar = []
    trk = [o for o in obs if o.kind == 'trk' and o.net != 'GND' and not o.ref.IsLocked()]
    for o in trk:   # önce incelt (yer açar)
        w = 2.0 if at_u16(o) else net_w(o.net)
        if o.w > w + 1e-6:
            o.w = w; o.bb = bbox_pts([o.a, o.b], w / 2); o.ref.SetWidth(MM(w))
    for o in trk:
        w = 2.0 if at_u16(o) else net_w(o.net)
        if o.w < w - 1e-6:
            if clearance_ok(o.a, o.b, w, o.net, obs, 0.8, edge, o):
                o.w = w; o.bb = bbox_pts([o.a, o.b], w / 2); o.ref.SetWidth(MM(w))
            else:
                dar.append((o.net, round(o.w, 2), round(math.dist(o.a, o.b), 1)))
    b.Save(P(d))
    print('sabitle: dar kalan', len(dar), dar[:20])


def _ang(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180.0


def _ang_ok(a0, b0, a1, b1, tol=0.4):
    """Yeni parça ya eski açısını korur ya da 45°'nin katıdır."""
    n = _ang(a1, b1)
    o = _ang(a0, b0)
    dd = min(abs(n - o), 180 - abs(n - o))
    if dd <= tol:
        return True
    m = n % 45.0
    return min(m, 45.0 - m) <= tol


def cmd_itele(d):
    """İnce (2,0 mm altı) alt yüz iz parçalarını, uçlarını 0,1–0,8 mm kaydırarak engelden uzaklaştırır ve
    ağın taban genişliğine (güç 2,5, diğer 2,0) çıkarır. Ped/geçiş üstündeki uçlar sabit;
    serbest uç (yalnız izlerin buluştuğu nokta) kayınca ona bağlı izler de birlikte uzar."""
    b = load(d)
    edge = edge_box(b)
    obs = build_obstacles(b, pcbnew.B_Cu)
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    gnd_ok = os.environ.get('IT_GND', '1') == '1'
    trk = [o for o in obs if o.kind == 'trk' and (gnd_ok or o.net != 'GND') and not o.ref.IsLocked()]
    fixed = set()
    for o in obs:
        if o.kind == 'via':
            fixed.add((o.net, key(o.a)))
    padpolys = [(o.net, o.poly) for o in obs if o.kind == 'pad']

    def is_fixed(net, p):
        if (net, key(p)) in fixed:
            return True
        return any(n == net and point_in_poly(p[0], p[1], poly) for n, poly in padpolys)

    R_IT = int(os.environ.get("IT_R", "4"))
    offs = [(dx * 0.2, dy * 0.2) for dx in range(-R_IT, R_IT + 1) for dy in range(-R_IT, R_IT + 1) if (dx or dy)]
    offs.sort(key=lambda v: math.hypot(*v))
    done = 0
    nsplit = [0]

    def add_seg(o, p, q, w):
        t = pcbnew.PCB_TRACK(b)
        t.SetStart(pcbnew.VECTOR2I(MM(p[0]), MM(p[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(q[0]), MM(q[1])))
        t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(w)); t.SetNet(o.ref.GetNet()); b.Add(t)
        n = Obs(); n.kind = 'trk'; n.net = o.net; n.a = p; n.b = q; n.w = w
        n.bb = bbox_pts([p, q], w / 2); n.ref = t; obs.append(n); trk.append(n)

    def jog_try(o, base):
        # 45° kaçış: a -> p1 (aynı yön) -> p2 (45°) -> p3 (paralel) -> p4 (45°) -> b
        L = math.dist(o.a, o.b)
        ux, uy = (o.b[0] - o.a[0]) / L, (o.b[1] - o.a[1]) / L
        px, py = -uy, ux
        for dl in (0.2, 0.4, 0.6, 0.8, 1.0, 1.3, 1.6):
            for sg in (1, -1):
                dd = dl * sg
                for s1 in (0.4, 1.0, 2.0, 3.5, 5.0):
                    for s2 in (0.4, 1.0, 2.0, 3.5, 5.0):
                        if s1 + s2 + 2 * dl + 0.5 > L:
                            continue
                        p1 = (o.a[0] + ux * s1, o.a[1] + uy * s1)
                        p2 = (p1[0] + ux * dl + px * dd, p1[1] + uy * dl + py * dd)
                        p4 = (o.b[0] - ux * s2, o.b[1] - uy * s2)
                        p3 = (p4[0] - ux * dl + px * dd, p4[1] - uy * dl + py * dd)
                        segs = [(o.a, p1), (p1, p2), (p2, p3), (p3, p4), (p4, o.b)]
                        if all(clearance_ok(p, q, base, o.net, obs, 0.8, edge, o) for p, q in segs):
                            o.b = p1; o.w = base; o.bb = bbox_pts([o.a, p1], base / 2)
                            o.ref.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1]))); o.ref.SetWidth(MM(base))
                            for p, q in segs[1:]:
                                add_seg(o, p, q, base)
                            nsplit[0] += 1
                            return True
        return False

    def split_try(o, base):
        L = math.dist(o.a, o.b)
        if L < 3.0:
            return False
        if jog_try(o, base):
            return True
        for f in (0.5, 0.35, 0.65, 0.25, 0.75):
            m0 = (o.a[0] + (o.b[0] - o.a[0]) * f, o.a[1] + (o.b[1] - o.a[1]) * f)
            for (dx, dy) in offs:
                m = (m0[0] + dx, m0[1] + dy)
                if not (_ang_ok(o.a, o.b, o.a, m, 0.4) and _ang_ok(o.a, o.b, m, o.b, 0.4)) or \
                        _ang(o.a, m) == _ang(o.a, o.b) and _ang(m, o.b) == _ang(o.a, o.b) and (dx or dy):
                    continue
                if clearance_ok(o.a, m, base, o.net, obs, 0.8, edge, o) and clearance_ok(m, o.b, base, o.net, obs, 0.8, edge, o):
                    t = pcbnew.PCB_TRACK(b)
                    t.SetStart(pcbnew.VECTOR2I(MM(m[0]), MM(m[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(o.b[0]), MM(o.b[1])))
                    t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(base)); t.SetNet(o.ref.GetNet()); b.Add(t)
                    n = Obs(); n.kind = 'trk'; n.net = o.net; n.a = m; n.b = o.b; n.w = base
                    n.bb = bbox_pts([m, o.b], base / 2); n.ref = t; obs.append(n); trk.append(n)
                    o.b = m; o.w = base; o.bb = bbox_pts([o.a, m], base / 2)
                    o.ref.SetEnd(pcbnew.VECTOR2I(MM(m[0]), MM(m[1]))); o.ref.SetWidth(MM(base))
                    nsplit[0] += 1
                    return True
        if L >= 6.0:
            # sığmadı: ortadan böl (genişlik aynı); serbest orta nokta sonraki turda kaydırılabilir
            m = ((o.a[0] + o.b[0]) / 2, (o.a[1] + o.b[1]) / 2)
            t = pcbnew.PCB_TRACK(b)
            t.SetStart(pcbnew.VECTOR2I(MM(m[0]), MM(m[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(o.b[0]), MM(o.b[1])))
            t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(o.w)); t.SetNet(o.ref.GetNet()); b.Add(t)
            n = Obs(); n.kind = 'trk'; n.net = o.net; n.a = m; n.b = o.b; n.w = o.w
            n.bb = bbox_pts([m, o.b], o.w / 2); n.ref = t; obs.append(n); trk.append(n)
            o.b = m; o.bb = bbox_pts([o.a, m], o.w / 2); o.ref.SetEnd(pcbnew.VECTOR2I(MM(m[0]), MM(m[1])))
        return False

    for rnd in range(int(os.environ.get('IT_TUR', '3'))):
        thin = [o for o in trk if o.w < (2.5 if o.net in POWER else 2.0) - 1e-6]
        thin.sort(key=lambda o: -math.dist(o.a, o.b))
        for o in thin:
            base = 2.5 if o.net in POWER else 2.0
            ends = []
            for p in (o.a, o.b):
                ends.append(None if is_fixed(o.net, p) else p)
            ok = False
            if ends[0] is None and ends[1] is None:
                ok = split_try(o, base)
                continue
            for mode in ('both', 'a', 'b'):
                if mode == 'both' and (ends[0] is None or ends[1] is None):
                    continue
                if mode == 'a' and ends[0] is None or mode == 'b' and ends[1] is None:
                    continue
                for (dx, dy) in offs:
                    na = (o.a[0] + dx, o.a[1] + dy) if mode in ('both', 'a') else o.a
                    nb = (o.b[0] + dx, o.b[1] + dy) if mode in ('both', 'b') else o.b
                    moved = {}
                    if na != o.a: moved[key(o.a)] = na
                    if nb != o.b: moved[key(o.b)] = nb
                    # etkilenen komşu izler
                    aff = [t for t in trk if t is not o and t.net == o.net and (key(t.a) in moved or key(t.b) in moved)]
                    plan = [(o, na, nb, base)]
                    for t in aff:
                        ta = moved.get(key(t.a), t.a); tb = moved.get(key(t.b), t.b)
                        if math.dist(ta, tb) < 0.3:
                            plan = None; break
                        plan.append((t, ta, tb, t.w))
                    if plan is None:
                        continue
                    skip = {id(t) for t, *_ in plan}
                    good = True
                    if not all(_ang_ok(t.a, t.b, ta, tb) for (t, ta, tb, w) in plan):
                        continue
                    for (t, ta, tb, w) in plan:
                        # kendi ağına ait olmayan engeller (planlanan izlerin eski konumları zaten aynı ağ)
                        if not clearance_ok(ta, tb, w, t.net, obs, 0.8, edge, t):
                            good = False; break
                    if not good:
                        continue
                    for (t, ta, tb, w) in plan:
                        t.a, t.b, t.w = ta, tb, w
                        t.bb = bbox_pts([ta, tb], w / 2)
                        t.ref.SetStart(pcbnew.VECTOR2I(MM(ta[0]), MM(ta[1])))
                        t.ref.SetEnd(pcbnew.VECTOR2I(MM(tb[0]), MM(tb[1])))
                        t.ref.SetWidth(MM(w))
                    ok = True; done += 1
                    break
                if ok:
                    break
            if not ok:
                split_try(o, base)
    b.Save(P(d))
    print(f'itele: {done} parca 2,0+ mm yapildi, {nsplit[0]} kirilma eklendi')


# ---------------------------------------------------------------- kaplama
def cmd_kaplama(d, min_thick=1.5):
    b = load(d)
    for z in list(b.Zones()):
        if not z.GetIsRuleArea():
            b.Remove(z)
    x0, y0, x1, y1 = edge_box(b)
    gnd = b.FindNet('GND')
    z = pcbnew.ZONE(b)
    z.SetLayer(pcbnew.B_Cu)
    z.SetNet(gnd)
    z.SetLocalClearance(MM(float(os.environ.get('ZONE_CLR', '0.8'))))
    z.SetMinThickness(MM(min_thick))
    z.SetThermalReliefGap(MM(1.0))
    z.SetThermalReliefSpokeWidth(MM(1.5))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    z.SetZoneName('GND_kaplama')
    ol = z.Outline(); ol.NewOutline()
    # kenar boşluğu dolgu ayarına bırakılmaz (python'da .kicad_dru yüklenmiyor): çerçeve 1 mm içeriden
    m = EDGE_CLR
    for x, y in ((x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)):
        ol.Append(MM(x), MM(y))
    b.Add(z)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    b.Save(P(d))
    print('kaplama tamam')



# ---------------------------------------------------------------- tamamla
VIA_D, VIA_DR = 2.6, 0.9


def islands(b):
    b.BuildConnectivity()
    c = b.GetConnectivity()
    res = {}
    for net in set(p.GetNetname() for p in b.GetPads()):
        if not net or net.startswith('unconnected'):
            continue
        pads = [p for p in b.GetPads() if p.GetNetname() == net]
        groups = []
        assigned = {}
        for p in pads:
            k = str(p.m_Uuid.AsString())
            if k in assigned:
                continue
            items = list(c.GetConnectedItems(p)) + [p]
            g = {'pads': [], 'tracks': [], 'zones': []}
            for it in items:
                tn = it.GetClass()
                if tn == 'PAD':
                    g['pads'].append(it); assigned[str(it.m_Uuid.AsString())] = len(groups)
                elif tn in ('PCB_TRACK', 'PCB_ARC'):
                    g['tracks'].append(it)
                elif tn == 'PCB_VIA':
                    g['tracks'].append(it)
                elif tn == 'ZONE':
                    g['zones'].append(it)
            groups.append(g)
        if len(groups) > 1:
            res[net] = groups
    return res


def near_pairs(A, B, maxd, limit, mind=4.0):
    """A x B çiftlerinden mind <= mesafe <= maxd olanları, kısadan uzuna, en çok limit tane (1 mm'de tekilleştirir)."""
    import heapq
    def dedup(L):
        seen = {}
        for it in L:
            k = (round(it[0][0]), round(it[0][1]), it[1] == 'PAD')
            if k not in seen or it[1] == 'PAD':
                seen[k] = it
        return list(seen.values())
    A = dedup(A); B = dedup(B)
    cell = maxd
    grid = {}
    for bb in B:
        grid.setdefault((int(bb[0][0] // cell), int(bb[0][1] // cell)), []).append(bb)
    out = []
    for a in A:
        cx, cy = int(a[0][0] // cell), int(a[0][1] // cell)
        for gx in (cx - 1, cx, cx + 1):
            for gy in (cy - 1, cy, cy + 1):
                for bb in grid.get((gx, gy), ()):
                    dd = math.dist(a[0], bb[0])
                    if mind <= dd <= maxd:
                        out.append((dd, id(a), id(bb), a, bb))
    out = heapq.nsmallest(limit, out, key=lambda x: x[0])
    return [(x[0], x[3], x[4]) for x in out]


def hv_pairs(A, B, maxd, limit, mind=4.0, G=0.5):
    """Yalnız yatay/dikey çiftler: A ve B noktaları G ızgarasına oturtulur, aynı x ya da aynı y olanlar eşlenir.
    Ped ('PAD') adayları yerinde kalır; ızgaraya oturan nokta (v, stub) olarak döner: stub = asıl nokta (iz parçası)."""
    def snap(L):
        out = {}
        for v, s in L:
            if s == 'PAD':
                k = (round(v[0], 3), round(v[1], 3)); out[k] = (v, s); continue
            q = (round(v[0] / G) * G, round(v[1] / G) * G)
            st = s if s is not None else (v if math.dist(v, q) > 1e-6 else None)
            if q not in out:
                out[q] = (q, st)
        return list(out.values())
    A = snap(A); B = snap(B)
    bx, by = {}, {}
    for bb in B:
        bx.setdefault(round(bb[0][0], 2), []).append(bb); by.setdefault(round(bb[0][1], 2), []).append(bb)
    out = []
    for a in A:
        for bb in bx.get(round(a[0][0], 2), []) + by.get(round(a[0][1], 2), []):
            dd = math.dist(a[0], bb[0])
            if mind <= dd <= maxd:
                out.append((dd, a, bb))
    out.sort(key=lambda x: x[0])
    return out[:limit]


def cmd_tamamla(d, skip_gnd=False):
    b = load(d)
    edge = edge_box(b)
    areas = [poly for nm, poly in rule_area_polys(b)]
    isl = islands(b)
    if skip_gnd:
        isl.pop('GND', None)
    if not isl:
        print('tamamla: eksik yok'); return
    obs = build_obstacles(b, pcbnew.B_Cu)
    fpads = [(p.GetNetname(), pad_poly(p, pcbnew.F_Cu)) for p in b.GetPads()]
    vias = [xy(v.GetPosition()) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
    jl = [(xy(t.GetStart()), xy(t.GetEnd())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu]
    R = VIA_D / 2
    # GND dolgu parçaları: 2 mm ızgara noktası -> parça no, ped -> parça no (bir kez)
    zgrid, zpad = [], {}
    for z in b.Zones():
        if z.GetNetname() != 'GND' or z.GetIsRuleArea():
            continue
        polys = z.GetFilledPolysList(pcbnew.B_Cu)
        n = polys.OutlineCount()
        for p in b.GetPads():
            if p.GetNetname() == 'GND':
                for i in range(n):
                    if polys.Contains(p.GetPosition(), i):
                        zpad[str(p.m_Uuid.AsString())] = i; break
        x = edge[0] + 2
        while x < edge[2] - 2:
            y = edge[1] + 2
            while y < edge[3] - 2:
                q = pcbnew.VECTOR2I(MM(x), MM(y))
                for i in range(n):
                    if polys.Contains(q, i):
                        zgrid.append(((x, y), i)); break
                y += 1.0
            x += 1.0
    added = []
    fails = []
    shared = []

    def via_ok(v, net):
        for poly in areas:
            if seg_poly(v, v, poly) < R + 0.2:
                return False
        if not clearance_ok(v, v, VIA_D, net, obs, 0.8, edge):
            return False
        for u in vias:
            if math.dist(u, v) < VIA_D + 0.8:
                return False
        return True

    def cands(g, net, other_center):
        out = []
        for t in g['tracks']:
            if t.GetClass() == 'PCB_VIA':
                continue
            if t.GetLayer() != pcbnew.B_Cu:
                continue
            a, c = xy(t.GetStart()), xy(t.GetEnd())
            L = math.dist(a, c); n = max(1, int(L / 1.0))
            for i in range(n + 1):
                out.append(((a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n), None))
        for p in g['pads']:
            pc0 = xy(p.GetPosition())
            if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and all(seg_poly(pc0, pc0, poly) >= 0.5 for poly in areas) \
                    and min(TM(p.GetSize(pcbnew.B_Cu).x), TM(p.GetSize(pcbnew.B_Cu).y)) >= 3.0:
                out.append((pc0, 'PAD'))
        for p in g['pads']:
            pc = xy(p.GetPosition())
            pr = max(TM(p.GetSize(pcbnew.B_Cu).x), TM(p.GetSize(pcbnew.B_Cu).y)) / 2
            for rr in (pr + 1.8, pr + 2.8, pr + 4.0, pr + 5.5, pr + 7.5, pr + 10.0, pr + 13.0):
                for k in range(24):
                    ang = 2 * math.pi * k / 24
                    out.append(((pc[0] + rr * math.cos(ang), pc[1] + rr * math.sin(ang)), pc))
        if zgrid:
            idxs = set()
            for p in g['pads']:
                k = zpad.get(str(p.m_Uuid.AsString()))
                if k is not None:
                    idxs.add(k)
            for (v, k) in zgrid:
                # 2 mm aralık (1 mm ızgaranın her ikinci noktası); pencere yok
                if k in idxs and int(round(v[0] - edge[0])) % 2 == 0 and int(round(v[1] - edge[1])) % 2 == 0:
                    out.append((v, None))
        return out

    def center(g):
        pts = [xy(p.GetPosition()) for p in g['pads']] or [(0, 0)]
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

    area_bb = [(bbox_pts(p), p) for p in areas]
    fpad_bb = [(bbox_pts(p), n2, p) for n2, p in fpads]

    import telkural as TK
    fboxes = [(fp.GetReference(), TK.full_box(fp), [(xy(p.GetPosition()), max(TM(p.GetSize(pcbnew.F_Cu).x), TM(p.GetSize(pcbnew.F_Cu).y)) / 2) for p in fp.Pads()]) for fp in b.GetFootprints()]

    def body_ok(a, c):
        lb = bbox_pts([a, c], 2.0)
        for ref, box, pads_ in fboxes:
            if not bbox_overlap(lb, (box[0], box[1], box[2], box[3])):
                continue
            parts = [(a, c)]
            own = False
            for (pc, pr) in pads_:
                if math.dist(pc, a) < 0.05 or math.dist(pc, c) < 0.05:
                    own = True
                    rr = pr + JUMPER_W / 2 + TK.TEL_PAY + 0.1
                    parts = [pp for part in parts for pp in TK.clip_out_circle(part[0], part[1], pc, rr)]
            for part in parts:
                if TK.seg_box_dist(part[0], part[1], box) < (0.1 if own else JUMPER_W / 2 + TK.TEL_PAY + 0.02):
                    return False
        return True

    def line_ok(a, c, net, maxlen=None, ends=None):
        maxlen = TK.TEL_MAX if maxlen is None else maxlen
        if math.dist(a, c) > maxlen:
            return False
        if not body_ok(a, c):
            return False
        ends = (a, c) if ends is None else ends
        for q in (a, c):
            if q[0] < edge[0] + 2.0 or q[1] < edge[1] + 2.0 or q[0] > edge[2] - 2.0 or q[1] > edge[3] - 2.0:
                return False
        own = lambda poly: any(point_in_poly(e[0], e[1], poly) for e in ends)
        lb = bbox_pts([a, c], 2.0)
        for bb_, poly in area_bb:
            if bbox_overlap(lb, bb_) and seg_poly(a, c, poly) < 0.3 + JUMPER_W / 2:
                return False
        for bb_, n2, poly in fpad_bb:
            if not bbox_overlap(lb, bb_):
                continue
            if own(poly):
                continue
            if seg_poly(a, c, poly) < 0.8 + JUMPER_W / 2:
                return False
        for u in vias:
            if u in (a, c):
                continue
            if seg_pt(*a, *c, *u) < R + 0.8 + JUMPER_W / 2:
                return False
        for (e, f) in jl:
            if seg_seg(a, c, e, f) < 0.8 + JUMPER_W:
                return False
        return True

    import time
    CU_W = float(os.environ.get('CU_W', '2.0'))
    big_edge = (edge[0] - 50, edge[1] - 50, edge[2] + 50, edge[3] + 50)

    def cu_pts(g):
        out = []
        for p in g['pads']:
            if p.IsOnLayer(pcbnew.B_Cu):
                out.append((xy(p.GetPosition()), 'PAD'))
                # oval ped: iz uzun ucundan girer (merkezden komşu pinlere 0,74 mm kalır) -> uç noktaları da başlangıç
                sx, sy = TM(p.GetSize().x), TM(p.GetSize().y)
                if p.GetShape() == pcbnew.PAD_SHAPE_OVAL and max(sx, sy) > 1.8 * min(sx, sy):
                    c = xy(p.GetPosition()); a = math.radians(p.GetOrientation().AsDegrees())
                    ux, uy = (math.cos(a), -math.sin(a)) if sx > sy else (math.sin(a), math.cos(a))
                    for sg in (1, -1):
                        out.append(((c[0] + sg * 1.6 * ux, c[1] + sg * 1.6 * uy), None))
        for t in g['tracks']:
            if t.GetClass() == 'PCB_VIA' or t.GetLayer() != pcbnew.B_Cu:
                continue
            a, c = xy(t.GetStart()), xy(t.GetEnd())
            n = max(1, int(math.dist(a, c) / 1.5))
            for i in range(n + 1):
                out.append(((a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n), None))
        return out

    def inside(q):
        m = EDGE_CLR + (2.5 if SABIT else CU_W) / 2
        return edge[0] + m <= q[0] <= edge[2] - m and edge[1] + m <= q[1] <= edge[3] - m

    def cw(net):
        return net_w(net) if SABIT else CU_W

    def cu_seg_ok(a, c, net):
        return clearance_ok(a, c, cw(net), net, obs, 0.8, big_edge)

    def copper_try(groups, net):
        # önce gruplar arası en kısa düz / L bağlantı (herhangi iki grup)
        P = [cu_pts(g) for g in groups]
        best = None
        for gi0 in range(len(groups)):
          for gi in range(gi0 + 1, len(groups)):
            A, B = P[gi0], P[gi]
            for L, a, bb in near_pairs(A, B, 30.0, 4000, mind=0.0):
                if best and L >= best[0]:
                    break
                pa, pb = a[0], bb[0]
                if (a[1] != 'PAD' and not inside(pa)) or (bb[1] != 'PAD' and not inside(pb)):
                    continue
                if cu_seg_ok(pa, pb, net):
                    best = (L, (gi0, gi), [(pa, pb)]); break
                for m in ((pa[0], pb[1]), (pb[0], pa[1])):
                    Lm = math.dist(pa, m) + math.dist(m, pb)
                    if Lm > 35 or (best and Lm >= best[0]) or not inside(m):
                        continue
                    if cu_seg_ok(pa, m, net) and cu_seg_ok(m, pb, net):
                        best = (Lm, (gi0, gi), [(pa, m), (m, pb)])
        if best:
            return (best[1], best[2])
        A = P[0]
        if net == 'GND':
            return None
        # ızgara A* (0,5 mm), en yakın grup için
        import heapq
        for gi in range(1, len(groups)):
            B = cu_pts(groups[gi])
            pr = near_pairs(A, B, float(os.environ.get('CU_MAXD', '45')), 1, mind=0.0)
            if not pr:
                continue
            L0, a0, b0 = pr[0]
            G = 0.5
            PADW = float(os.environ.get('CU_PAD', '12'))
            x0 = min(a0[0][0], b0[0][0]) - PADW; y0 = min(a0[0][1], b0[0][1]) - PADW
            x1 = max(a0[0][0], b0[0][0]) + PADW; y1 = max(a0[0][1], b0[0][1]) + PADW
            nx, ny = int((x1 - x0) / G) + 1, int((y1 - y0) / G) + 1
            free = {}
            def ok(i, j):
                k = (i, j)
                if k not in free:
                    q = (x0 + i * G, y0 + j * G)
                    free[k] = inside(q) and cu_seg_ok(q, q, net)
                return free[k]
            def cell(q):
                return (int(round((q[0] - x0) / G)), int(round((q[1] - y0) / G)))
            starts = {cell(a[0]): a[0] for a in A if x0 <= a[0][0] <= x1 and y0 <= a[0][1] <= y1}
            goals = {cell(bb[0]): bb[0] for bb in B if x0 <= bb[0][0] <= x1 and y0 <= bb[0][1] <= y1}
            gx = [k[0] for k in goals]; gy = [k[1] for k in goals]
            def h(k):
                return min(math.hypot(k[0] - g[0], k[1] - g[1]) for g in goals) if len(goals) < 40 else 0
            pq = []; dist = {}; prev = {}
            for k in starts:
                if 0 <= k[0] < nx and 0 <= k[1] < ny:
                    dist[k] = 0; heapq.heappush(pq, (h(k), 0, k))
            found = None; steps = 0
            while pq and steps < int(os.environ.get('CU_STEPS', '60000')):
                f, dcur, k = heapq.heappop(pq); steps += 1
                if dcur > dist.get(k, 1e9):
                    continue
                if k in goals:
                    found = k; break
                for di, dj, w in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                    n2 = (k[0] + di, k[1] + dj)
                    if not (0 <= n2[0] < nx and 0 <= n2[1] < ny):
                        continue
                    if n2 not in goals and n2 not in starts and not ok(*n2):
                        continue
                    nd = dcur + w
                    if nd < dist.get(n2, 1e9):
                        dist[n2] = nd; prev[n2] = k; heapq.heappush(pq, (nd + h(n2), nd, n2))
            if not found:
                continue
            path = [found]
            while path[-1] in prev:
                path.append(prev[path[-1]])
            path.reverse()
            pts = [starts.get(path[0], (x0 + path[0][0] * G, y0 + path[0][1] * G))] + \
                  [(x0 + k[0] * G, y0 + k[1] * G) for k in path[1:-1]] + [goals[path[-1]]]
            # ip çekme: en uzak görünür noktaya bağla
            segs = []; i = 0
            while i < len(pts) - 1:
                j = len(pts) - 1
                while j > i + 1 and not cu_seg_ok(pts[i], pts[j], net):
                    j -= 1
                if not cu_seg_ok(pts[i], pts[j], net):
                    segs = None; break
                segs.append((pts[i], pts[j])); i = j
            if segs and sum(math.dist(*sg) for sg in segs) < float(os.environ.get('CU_MAXL', '60')):
                return ((0, gi), segs)
        return None

    def bakir_tel(groups, net, t_net):
        """iki yönlü: her iki gruptan alt yüz bakır taşkını (en çok CU_FLOOD mm), ulaşılan iki nokta arasında tek yatay/dikey tel"""
        import heapq
        G = 0.5
        FL = float(os.environ.get('CU_FLOOD', '40'))
        def flood(g, x0, y0, x1, y1):
            free = {}
            def okc(k):
                if k not in free:
                    q = (x0 + k[0] * G, y0 + k[1] * G)
                    free[k] = inside(q) and cu_seg_ok(q, q, net)
                return free[k]
            starts = {}
            for s_ in cu_pts(g):
                k = (int(round((s_[0][0] - x0) / G)), int(round((s_[0][1] - y0) / G)))
                starts[k] = s_[0]
            dist = {k: 0.0 for k in starts}; prev = {}
            pq = [(0.0, k) for k in starts]; heapq.heapify(pq); order = []
            while pq:
                dcur, k = heapq.heappop(pq)
                if dcur > dist.get(k, 1e9):
                    continue
                order.append(k)
                for di, dj, w in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                    n2 = (k[0] + di, k[1] + dj); nd = dcur + w * G
                    if nd > FL or n2[0] < 0 or n2[1] < 0 or x0 + n2[0] * G > x1 or y0 + n2[1] * G > y1:
                        continue
                    if nd < dist.get(n2, 1e9) and okc(n2):
                        dist[n2] = nd; prev[n2] = k; heapq.heappush(pq, (nd, n2))
            return starts, dist, prev, order
        def path_of(k, starts, prev, x0, y0):
            cells = [k]
            while cells[-1] in prev:
                cells.append(prev[cells[-1]])
            v = (x0 + k[0] * G, y0 + k[1] * G)
            if k in starts:
                return []
            pts = [v] + [(x0 + c[0] * G, y0 + c[1] * G) for c in cells[1:-1]] + [starts[cells[-1]]]
            segs = []; i = 0
            while i < len(pts) - 1:
                j = len(pts) - 1
                while j > i + 1 and not cu_seg_ok(pts[i], pts[j], net):
                    j -= 1
                if not cu_seg_ok(pts[i], pts[j], net):
                    return None
                segs.append((pts[i], pts[j])); i = j
            return segs
        best = None
        for gi in range(1, len(groups)):
            if time.time() - t_net > float(os.environ.get('TAMAMLA_SN', '120')):
                break
            allp = [s_[0] for g in (groups[0], groups[gi]) for s_ in cu_pts(g)]
            if not allp:
                continue
            M_ = FL + 3
            x0 = math.floor((min(p[0] for p in allp) - M_) / G) * G; y0 = math.floor((min(p[1] for p in allp) - M_) / G) * G
            x1 = max(p[0] for p in allp) + M_; y1 = max(p[1] for p in allp) + M_
            SA = flood(groups[0], x0, y0, x1, y1)
            SB = flood(groups[gi], x0, y0, x1, y1)
            vok = {}
            def vcan(k):
                if k not in vok:
                    vok[k] = via_ok((x0 + k[0] * G, y0 + k[1] * G), net)
                return vok[k]
            bx, by = {}, {}
            for k in SB[3]:
                if k in SB[0]:
                    continue
                bx.setdefault(k[0], []).append(k); by.setdefault(k[1], []).append(k)
            nmax = int(TK.TEL_MAX / G)
            npair = nline = 0
            for ka in SA[3]:
                if ka in SA[0]:
                    continue
                da = SA[1][ka]
                if best and da >= best[0]:
                    break
                if not vcan(ka):
                    continue
                for kb in bx.get(ka[0], []) + by.get(ka[1], []):
                    L = math.hypot(ka[0] - kb[0], ka[1] - kb[1]) * G
                    if L < 4.0 or L > TK.TEL_MAX:
                        continue
                    tot = da + SB[1][kb] + L
                    if best and tot >= best[0]:
                        continue
                    if not vcan(kb):
                        continue
                    npair += 1
                    va = (x0 + ka[0] * G, y0 + ka[1] * G); vb = (x0 + kb[0] * G, y0 + kb[1] * G)
                    if not line_ok(va, vb, net):
                        nline += 1; continue
                    pa = path_of(ka, SA[0], SA[2], x0, y0); pb = path_of(kb, SB[0], SB[2], x0, y0)
                    if pa is None or pb is None:
                        continue
                    best = (tot, gi, pa, pb, va, vb)
                if npair > 20000:
                    break
            if os.environ.get('BT_DEBUG'):
                print('bakir_tel', net, gi, 'A', len(SA[3]), 'B', len(SB[3]), 'cift', npair, 'cizgi_red', nline, 'bulundu', bool(best), flush=True)
        if not best:
            return None
        tot, gi, pa, pb, va, vb = best
        return (0, gi, pa + pb, va, (vb, None), tot)

    def bakir_tel2(groups, net, t_net):
        """bakır → tel → bakır → tel → bakır (en çok TEL2_N tel). Durum (hücre, tel sayısı) üzerinde Dijkstra;
        bakır adımı G, tel atlaması L + TEL2_CEZA. Hedef: B grubunun bakır taşkınına ulaşmak.
        Dönüş: (gi, bakir_parcalari, [(va, vb), ...], toplam) ya da None."""
        import heapq
        G = 0.5
        FL = float(os.environ.get('CU_FLOOD', '40'))
        NT = int(os.environ.get('TEL2_N', '2')); CEZA = float(os.environ.get('TEL2_CEZA', '8'))
        CUMAX = float(os.environ.get('TEL2_CUMAX', '160'))
        for gi in range(1, len(groups)):
            allp = [s_[0] for g in (groups[0], groups[gi]) for s_ in cu_pts(g)]
            if not allp:
                continue
            M_ = 20
            x0 = math.floor((min(p[0] for p in allp) - M_) / G) * G; y0 = math.floor((min(p[1] for p in allp) - M_) / G) * G
            x1 = max(p[0] for p in allp) + M_; y1 = max(p[1] for p in allp) + M_
            nx, ny = int((x1 - x0) / G), int((y1 - y0) / G)
            P = lambda k: (x0 + k[0] * G, y0 + k[1] * G)
            free = {}; vok = {}
            def okc(k):
                if k not in free:
                    q = P(k); free[k] = 0 <= k[0] <= nx and 0 <= k[1] <= ny and inside(q) and cu_seg_ok(q, q, net)
                return free[k]
            def vcan(k):
                if k not in vok:
                    vok[k] = via_ok(P(k), net)
                return vok[k]
            # B tarafı: tek yönlü bakır taşkını (hedef kümesi)
            sB = {}
            for s_ in cu_pts(groups[gi]):
                sB[(int(round((s_[0][0] - x0) / G)), int(round((s_[0][1] - y0) / G)))] = s_[0]
            dB = {k: 0.0 for k in sB}; pB = {}; pq = [(0.0, k) for k in sB]; heapq.heapify(pq)
            while pq:
                dc, k = heapq.heappop(pq)
                if dc > dB.get(k, 1e9):
                    continue
                for di, dj, w in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                    n2 = (k[0] + di, k[1] + dj); nd = dc + w * G
                    if nd <= FL and nd < dB.get(n2, 1e9) and okc(n2):
                        dB[n2] = nd; pB[n2] = k; heapq.heappush(pq, (nd, n2))
            # A tarafı: (hücre, tel) durumları
            sA = {}
            for s_ in cu_pts(groups[0]):
                sA[(int(round((s_[0][0] - x0) / G)), int(round((s_[0][1] - y0) / G)))] = s_[0]
            dist = {(k, 0): 0.0 for k in sA}; cu = {(k, 0): 0.0 for k in sA}; prev = {}
            pq = [(0.0, k, 0) for k in sA]; heapq.heapify(pq)
            best = None; nlin = 0
            while pq:
                if time.time() - t_net > float(os.environ.get('TAMAMLA_SN', '120')):
                    break
                dc, k, w = heapq.heappop(pq)
                if dc > dist.get((k, w), 1e9):
                    continue
                if best and dc >= best[0]:
                    break
                if w > 0 and k in dB:
                    tot = dc + dB[k]
                    if not best or tot < best[0]:
                        best = (tot, (k, w))
                    continue
                # bakır adımları
                for di, dj, ww in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                    n2 = (k[0] + di, k[1] + dj); nd = dc + ww * G; nc = cu[(k, w)] + ww * G
                    if nc <= CUMAX and nd < dist.get((n2, w), 1e9) and okc(n2):
                        dist[(n2, w)] = nd; cu[(n2, w)] = nc; prev[(n2, w)] = ((k, w), 'cu'); heapq.heappush(pq, (nd, n2, w))
                # tel atlamaları
                if w >= NT or k in sA or prev.get((k, w), (None, ''))[1] == 'tel' or not vcan(k):
                    continue
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    for st in range(int(4.0 / G), int(TK.TEL_MAX / G) + 1):
                        n2 = (k[0] + di * st, k[1] + dj * st); L = st * G; nd = dc + L + CEZA
                        if nd >= dist.get((n2, w + 1), 1e9) or (best and nd >= best[0]):
                            continue
                        if not okc(n2) or not vcan(n2):
                            continue
                        if not line_ok(P(k), P(n2), net):
                            nlin += 1; continue
                        dist[(n2, w + 1)] = nd; cu[(n2, w + 1)] = cu[(k, w)]; prev[(n2, w + 1)] = ((k, w), 'tel')
                        heapq.heappush(pq, (nd, n2, w + 1))
            if os.environ.get('BT_DEBUG'):
                print('bakir_tel2', net, gi, 'durum', len(dist), 'cizgi_red', nlin, 'bulundu', bool(best), flush=True)
            if not best:
                continue
            # geri izleme: bakır koşuları ve teller
            st_ = best[1]; runs = [[st_[0]]]; wires = []
            while st_ in prev:
                ps, kind = prev[st_]
                if kind == 'tel':
                    wires.append((P(ps[0]), P(st_[0]))); runs.append([ps[0]])
                else:
                    runs[-1].append(ps[0])
                st_ = ps
            def simp(pts):
                segs = []; i = 0
                while i < len(pts) - 1:
                    j = len(pts) - 1
                    while j > i + 1 and not cu_seg_ok(pts[i], pts[j], net):
                        j -= 1
                    if not cu_seg_ok(pts[i], pts[j], net):
                        return None
                    if math.dist(pts[i], pts[j]) > 1e-6:
                        segs.append((pts[i], pts[j]))
                    i = j
                return segs
            segs = []
            for ri, r in enumerate(runs):
                pts = [P(c) for c in r]
                if ri == len(runs) - 1 and r[-1] in sA:
                    pts[-1] = sA[r[-1]]
                s2 = simp(pts)
                if s2 is None:
                    return None
                segs += s2
            kb = best[1][0]; cells = [kb]
            while cells[-1] in pB:
                cells.append(pB[cells[-1]])
            if len(cells) > 1 or kb not in sB:
                pts = [P(c) for c in cells]
                if cells[-1] in sB:
                    pts[-1] = sB[cells[-1]]
                s2 = simp(pts)
                if s2 is None:
                    return None
                segs += s2
            # yeni teller birbirine ve öteki telin deliklerine yeterince uzak mı
            for i in range(len(wires)):
                for j in range(i + 1, len(wires)):
                    if seg_seg(*wires[i], *wires[j]) < 0.8 + JUMPER_W:
                        return None
                    for q in wires[j]:
                        if seg_pt(*wires[i][0], *wires[i][1], *q) < R + 0.8 + JUMPER_W / 2:
                            return None
            return (gi, segs, wires, best[0])
        return None

    def hv_snap(L, G=0.5):
        out = {}
        for v, s in L:
            if s == 'PAD':
                out[(round(v[0], 3), round(v[1], 3))] = (v, s); continue
            q = (round(v[0] / G) * G, round(v[1] / G) * G)
            if q not in out:
                out[q] = (q, s if s is not None else (v if math.dist(v, q) > 1e-6 else None))
        return list(out.values())

    once = os.environ.get('TAMAMLA_ONCE', '').split(',')
    order = sorted(isl.items(), key=lambda kv: (kv[0] not in once, kv[0]))
    for net, groups in order:
        groups = list(groups)
        t_net = time.time()
        while len(groups) > 1:
            if time.time() - t_net > float(os.environ.get('TAMAMLA_SN', '120')):
                fails.append(net + '(sure)'); break
            # önce alt yüzde düz / tek dirsekli bakır iz dene (tel gerekmesin)
            cu = copper_try(groups, net)
            if cu:
                (gk, gi), segs = cu
                ni = b.FindNet(net)
                for (p0, p1) in segs:
                    t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(p0[0]), MM(p0[1])))
                    t.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1]))); t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(cw(net))); t.SetNet(ni); b.Add(t)
                    o = Obs(); o.kind = 'trk'; o.net = net; o.a = p0; o.b = p1; o.w = cw(net)
                    o.bb = bbox_pts([p0, p1], cw(net) / 2); o.ref = t; obs.append(o)
                    groups[gk]['tracks'].append(t)
                added.append((net, round(sum(math.dist(*sg) for sg in segs), 1), 'bakir'))
                g1 = groups.pop(gi)
                for k in groups[gk]:
                    groups[gk][k] += g1[k]
                continue
            best = None
            g0 = groups[0]
            c0 = center(g0)
            A = [(v, s) for v, s in cands(g0, net, center(groups[1])) ]
            for gi in range(1, len(groups)):
                g1 = groups[gi]
                B = cands(g1, net, c0)
                pairs = (hv_pairs if TEL_HV else near_pairs)(A, B, TK.TEL_MAX + 0.01, 60000)
                cache = {}
                for L, a, bb in pairs[:60000]:
                    if best and L >= best[0]:
                        break
                    if L < 4.0:
                        continue
                    okk = True
                    for (v, stub) in (a, bb):
                        if stub == 'PAD':
                            continue
                        k = (round(v[0], 2), round(v[1], 2), None if stub is None else (round(stub[0], 2), round(stub[1], 2)))
                        if k not in cache:
                            r = via_ok(v, net)
                            if r and stub is not None:
                                r = clearance_ok(stub, v, cw(net), net, obs, 0.8, edge)
                            cache[k] = r
                        if not cache[k]:
                            okk = False; break
                    if not okk:
                        continue
                    if line_ok(a[0], bb[0], net):
                        best = (L, a, bb, gi)
                        break
            if not best and TEL_HV and os.environ.get('BAKIR_TEL', '1') == '1':
                bt = bakir_tel(groups, net, t_net)
                if bt:
                    gsrc, gdst, path, v, tgt, Ltot = bt
                    ni = b.FindNet(net); W_ = cw(net)
                    for (p0, p1) in path:
                        tt = pcbnew.PCB_TRACK(b); tt.SetStart(pcbnew.VECTOR2I(MM(p0[0]), MM(p0[1])))
                        tt.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1]))); tt.SetLayer(pcbnew.B_Cu); tt.SetWidth(MM(W_)); tt.SetNet(ni); b.Add(tt)
                        o = Obs(); o.kind = 'trk'; o.net = net; o.a = p0; o.b = p1; o.w = W_; o.bb = bbox_pts([p0, p1], W_ / 2); o.ref = tt; obs.append(o)
                    for (q, stub) in ((v, None), tgt):
                        if stub == 'PAD':
                            for pp in b.GetPads():
                                if math.dist(xy(pp.GetPosition()), q) < 0.01:
                                    pp.SetDrillSize(pcbnew.VECTOR2I(MM(1.2), MM(1.2)))
                                    shared.append(pp.GetParentFootprint().GetReference() + '.' + pp.GetNumber())
                            vias.append(q); continue
                        via = pcbnew.PCB_VIA(b); via.SetPosition(pcbnew.VECTOR2I(MM(q[0]), MM(q[1])))
                        via.SetWidth(MM(VIA_D)); via.SetDrill(MM(VIA_DR)); via.SetNet(ni); b.Add(via); vias.append(q)
                        o = Obs(); o.kind = 'via'; o.net = net; o.a = q; o.b = q; o.w = VIA_D
                        o.bb = (q[0] - R, q[1] - R, q[0] + R, q[1] + R); o.ref = via; obs.append(o)
                        if stub is not None:
                            tt = pcbnew.PCB_TRACK(b); tt.SetStart(pcbnew.VECTOR2I(MM(stub[0]), MM(stub[1])))
                            tt.SetEnd(pcbnew.VECTOR2I(MM(q[0]), MM(q[1]))); tt.SetLayer(pcbnew.B_Cu); tt.SetWidth(MM(W_)); tt.SetNet(ni); b.Add(tt)
                            o = Obs(); o.kind = 'trk'; o.net = net; o.a = stub; o.b = q; o.w = W_; o.bb = bbox_pts([stub, q], W_ / 2); o.ref = tt; obs.append(o)
                    tt = pcbnew.PCB_TRACK(b); tt.SetStart(pcbnew.VECTOR2I(MM(v[0]), MM(v[1]))); tt.SetEnd(pcbnew.VECTOR2I(MM(tgt[0][0]), MM(tgt[0][1])))
                    tt.SetLayer(pcbnew.F_Cu); tt.SetWidth(MM(JUMPER_W)); tt.SetNet(ni); b.Add(tt); jl.append((v, tgt[0]))
                    added.append((net, round(Ltot, 1), 'bakir+tel'))
                    ga, gb = sorted((gsrc, gdst))
                    g1 = groups.pop(gb)
                    for k in groups[ga]:
                        groups[ga][k] += g1[k]
                    continue
            if not best and TEL_HV and os.environ.get('BAKIR_TEL2', '0') == '1':
                bt2 = bakir_tel2(groups, net, t_net)
                if bt2:
                    gdst, path, wires, Ltot = bt2
                    ni = b.FindNet(net); W_ = cw(net)
                    for (p0, p1) in path:
                        tt = pcbnew.PCB_TRACK(b); tt.SetStart(pcbnew.VECTOR2I(MM(p0[0]), MM(p0[1])))
                        tt.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1]))); tt.SetLayer(pcbnew.B_Cu); tt.SetWidth(MM(W_)); tt.SetNet(ni); b.Add(tt)
                        o = Obs(); o.kind = 'trk'; o.net = net; o.a = p0; o.b = p1; o.w = W_; o.bb = bbox_pts([p0, p1], W_ / 2); o.ref = tt; obs.append(o)
                    for (va_, vb_) in wires:
                        for q in (va_, vb_):
                            via = pcbnew.PCB_VIA(b); via.SetPosition(pcbnew.VECTOR2I(MM(q[0]), MM(q[1])))
                            via.SetWidth(MM(VIA_D)); via.SetDrill(MM(VIA_DR)); via.SetNet(ni); b.Add(via); vias.append(q)
                            o = Obs(); o.kind = 'via'; o.net = net; o.a = q; o.b = q; o.w = VIA_D
                            o.bb = (q[0] - R, q[1] - R, q[0] + R, q[1] + R); o.ref = via; obs.append(o)
                        tt = pcbnew.PCB_TRACK(b); tt.SetStart(pcbnew.VECTOR2I(MM(va_[0]), MM(va_[1]))); tt.SetEnd(pcbnew.VECTOR2I(MM(vb_[0]), MM(vb_[1])))
                        tt.SetLayer(pcbnew.F_Cu); tt.SetWidth(MM(JUMPER_W)); tt.SetNet(ni); b.Add(tt); jl.append((va_, vb_))
                    added.append((net, round(Ltot, 1), f'bakir+{len(wires)}tel'))
                    g1 = groups.pop(gdst)
                    for k in groups[0]:
                        groups[0][k] += g1[k]
                    continue
            bend = None
            if not best and os.environ.get('TEL_KIVRIK', '0') != '1':
                fails.append(net); break
            if not best:
                # tek kıvrımlı tel: a -> m -> b, m havada (delik yok)
                for gi in range(1, len(groups)):
                    B = cands(groups[gi], net, c0)
                    pairs = near_pairs(A, B, 35.0, 20000)
                    tried = 0
                    for L0, a, bb in pairs:
                        if L0 < 4.0 or L0 > 35:
                            continue
                        okk = True
                        for (v, stub) in (a, bb):
                            if stub == 'PAD':
                                continue
                            if not via_ok(v, net) or (stub is not None and not clearance_ok(stub, v, CU_W, net, obs, 0.8, edge)):
                                okk = False; break
                        if not okk:
                            continue
                        tried += 1
                        if tried > 60 or time.time() - t_net > float(os.environ.get('TAMAMLA_SN', '120')):
                            break
                        mx0, my0 = (a[0][0] + bb[0][0]) / 2, (a[0][1] + bb[0][1]) / 2
                        found = None
                        for ix in range(-10, 11):
                            for iy in range(-10, 11):
                                m = (mx0 + ix * 1.5, my0 + iy * 1.5)
                                Lt = math.dist(a[0], m) + math.dist(m, bb[0])
                                if Lt > 40 or (found and Lt >= found[0]):
                                    continue
                                if line_ok(a[0], m, net, ends=(a[0],)) and line_ok(m, bb[0], net, ends=(bb[0],)):
                                    found = (Lt, m)
                        if found and (bend is None or found[0] < bend[0]):
                            bend = (found[0], a, bb, gi, found[1])
                            break
                    if bend:
                        break
                if not bend:
                    fails.append(net); break
                L, a, bb, gi, mid = bend
                best = (L, a, bb, gi)
            L, a, bb, gi = best
            ni = b.FindNet(net)
            for (v, stub) in (a, bb):
                if stub == 'PAD':
                    for p in b.GetPads():
                        if math.dist(xy(p.GetPosition()), v) < 0.01:
                            p.SetDrillSize(pcbnew.VECTOR2I(MM(1.2), MM(1.2)))
                            shared.append(p.GetParentFootprint().GetReference() + '.' + p.GetNumber())
                    vias.append(v)
                    continue
                via = pcbnew.PCB_VIA(b); via.SetPosition(pcbnew.VECTOR2I(MM(v[0]), MM(v[1])))
                via.SetWidth(MM(VIA_D)); via.SetDrill(MM(VIA_DR)); via.SetNet(ni); b.Add(via)
                vias.append(v)
                o = Obs(); o.kind = 'via'; o.net = net; o.a = v; o.b = v; o.w = VIA_D
                o.bb = (v[0] - R, v[1] - R, v[0] + R, v[1] + R); o.ref = via; obs.append(o)
                if stub is not None:
                    t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(stub[0]), MM(stub[1])))
                    t.SetEnd(pcbnew.VECTOR2I(MM(v[0]), MM(v[1]))); t.SetLayer(pcbnew.B_Cu); t.SetWidth(MM(cw(net))); t.SetNet(ni); b.Add(t)
                    o = Obs(); o.kind = 'trk'; o.net = net; o.a = stub; o.b = v; o.w = cw(net)
                    o.bb = bbox_pts([stub, v], cw(net) / 2); o.ref = t; obs.append(o)
            segs = [(a[0], bb[0])] if not bend else [(a[0], bend[4]), (bend[4], bb[0])]
            for (p0, p1) in segs:
                t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(MM(p0[0]), MM(p0[1])))
                t.SetEnd(pcbnew.VECTOR2I(MM(p1[0]), MM(p1[1]))); t.SetLayer(pcbnew.F_Cu); t.SetWidth(MM(JUMPER_W)); t.SetNet(ni); b.Add(t)
                jl.append((p0, p1))
            added.append((net, round(L, 1), 'kivrik' if bend else 'duz'))
            g1 = groups.pop(gi)
            for k in g0:
                g0[k] += g1[k]
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    b.Save(P(d))
    print(f'tamamla: {len(added)} tel eklendi {added}; basarisiz: {fails}; ortak delik: {shared}')


def cmd_buda(d):
    """Sarkan alt yüz iz parçalarını (bir ucu hiçbir şeye değmeyen) siler."""
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    total = 0
    for _round in range(1):  # tek tur; silme olduysa kendini yeni süreçte tekrar çağırır (SWIG Remove sonrası güvenilmez)
        b = load(d)
        pads = [(p.GetNetname(), pad_poly(p, pcbnew.B_Cu)) for p in b.GetPads()]
        vias = {key(xy(v.GetPosition())): v.GetNetname() for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T}
        trs = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu]
        cand = [t for t in trs if not t.IsLocked() and t.GetNetname() != 'GND']
        cnt = {}
        for t in trs:
            for q in (xy(t.GetStart()), xy(t.GetEnd())):
                cnt[(t.GetNetname(), key(q))] = cnt.get((t.GetNetname(), key(q)), 0) + 1
        dead = []
        for t in cand:
            for q in (xy(t.GetStart()), xy(t.GetEnd())):
                if cnt[(t.GetNetname(), key(q))] > 1 or vias.get(key(q)) == t.GetNetname():
                    continue
                if any(n == t.GetNetname() and point_in_poly(q[0], q[1], poly) for n, poly in pads):
                    continue
                # başka izin ortasına değiyor mu
                if any(o is not t and o.GetNetname() == t.GetNetname() and seg_pt(*xy(o.GetStart()), *xy(o.GetEnd()), *q) < 0.05 for o in trs):
                    continue
                dead.append(t); break
        if not dead:
            break
        for t in dead:
            b.Remove(t)
        total += len(dead)
        pcbnew.ZONE_FILLER(b).Fill(b.Zones())
        b.Save(P(d))
    print('buda:', total, 'sarkan iz silindi', flush=True)
    if total:
        import subprocess
        subprocess.run([sys.executable, os.path.abspath(__file__), 'buda', d])


def cmd_ortakdelik(d):
    """(a) Aynı ağın pedine binen geçiş deliği -> tel ucu pedin kendisine taşınır, delik ve saplama silinir.
    (b) Ucu bir PTH pedin üstünde biten her tel için ped deliği 1,2 mm yapılır (tel + bacak aynı delik).
    (c) Telin havada dallandığı (3+ uç) noktaya, yer varsa geçiş deliği konur; yoksa uyarı."""
    b = load(d)
    key = lambda p: (round(p[0], 2), round(p[1], 2))
    pads = [p for p in b.GetPads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    moved = 0
    # (a)
    vias = [v for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
    rm = []
    snap = {}
    for v in vias:
        vp = xy(v.GetPosition())
        for p in pads:
            if p.GetNetname() != v.GetNetname():
                continue
            if min(TM(p.GetSize(pcbnew.B_Cu).x), TM(p.GetSize(pcbnew.B_Cu).y)) < 3.0:
                continue   # küçük pedde 1,2 mm delik halkayı inceltir: ayrı geçiş deliği kalsın
            pp = xy(p.GetPosition())
            pr = max(TM(p.GetSize(pcbnew.B_Cu).x), TM(p.GetSize(pcbnew.B_Cu).y)) / 2
            if math.dist(vp, pp) < pr + TM(v.GetWidth(pcbnew.F_Cu)) / 2 + 0.5:
                snap[key(vp)] = pp; rm.append(v); break
    areas = [poly for nm, poly in rule_area_polys(b)]
    fpads = [(p.GetNetname(), pad_poly(p, pcbnew.F_Cu)) for p in b.GetPads()]
    tops = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu]
    allvias = [(xy(v.GetPosition()), v.GetNetname()) for v in vias]

    def jl_ok(a, c, net, skip_tracks, skip_via):
        if any(seg_poly(a, c, poly) < 0.3 + JUMPER_W / 2 for poly in areas):
            return False
        for n2, poly in fpads:
            if n2 == net and (point_in_poly(a[0], a[1], poly) or point_in_poly(c[0], c[1], poly)):
                continue
            if seg_poly(a, c, poly) < 0.8 + JUMPER_W / 2:
                return False
        for (u, n2) in allvias:
            if key(u) == skip_via or (n2 == net and key(u) in (key(a), key(c))):
                continue
            if seg_pt(*a, *c, *u) < VIA_D / 2 + 0.8 + JUMPER_W / 2:
                return False
        for o in tops:
            if o in skip_tracks or o.GetNetname() == net:
                continue
            if seg_seg(a, c, xy(o.GetStart()), xy(o.GetEnd())) < 0.8 + JUMPER_W:
                return False
        return True
    keep = []
    for v in rm:
        q = key(xy(v.GetPosition())); pp = snap[q]
        aff = [t for t in tops if q in (key(xy(t.GetStart())), key(xy(t.GetEnd())))]
        newsegs = []
        for t in aff:
            a, c = xy(t.GetStart()), xy(t.GetEnd())
            if key(a) == q: a = pp
            if key(c) == q: c = pp
            newsegs.append((t, a, c))
        if all(jl_ok(a, c, t.GetNetname(), aff, q) for t, a, c in newsegs):
            for t, a, c in newsegs:
                t.SetStart(pcbnew.VECTOR2I(MM(a[0]), MM(a[1]))); t.SetEnd(pcbnew.VECTOR2I(MM(c[0]), MM(c[1]))); moved += 1
            keep.append(v)
    rm = keep
    for v in rm:
        b.Remove(v)
    b.Save(P(d))
    b = load(d)
    # B.Cu saplamaları sıfır uzunluk / pedin içinde kalanlar
    pads = [p for p in b.GetPads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    stubs = []
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu:
            a, c = xy(t.GetStart()), xy(t.GetEnd())
            for p in pads:
                if p.GetNetname() == t.GetNetname():
                    poly = pad_poly(p, pcbnew.B_Cu)
                    if point_in_poly(a[0], a[1], poly) and point_in_poly(c[0], c[1], poly):
                        stubs.append(t); break
    for t in stubs:
        b.Remove(t)
    b.Save(P(d))
    b = load(d)
    pads = [p for p in b.GetPads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
    # (b)
    ends = {}
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
            for q in (xy(t.GetStart()), xy(t.GetEnd())):
                ends[key(q)] = ends.get(key(q), 0) + 1
    big = []
    for p in pads:
        if key(xy(p.GetPosition())) in ends and TM(p.GetDrillSize().x) < 1.2:
            p.SetDrillSize(pcbnew.VECTOR2I(MM(1.2), MM(1.2)))
            big.append(p.GetParentFootprint().GetReference() + '.' + p.GetNumber())
    # (c)
    viapos = {key(xy(v.GetPosition())) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T}
    padpos = {key(xy(p.GetPosition())) for p in pads}
    added, warn = 0, []
    for q, n in ends.items():
        if n >= 3 and q not in viapos and q not in padpos:
            net = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and key(xy(t.GetStart())) == q][0].GetNet()
            obs = build_obstacles(b, pcbnew.B_Cu)
            if clearance_ok(q, q, VIA_D, net.GetNetname(), obs, 0.8, edge_box(b)):
                v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(MM(q[0]), MM(q[1]))); v.SetWidth(MM(VIA_D)); v.SetDrill(MM(VIA_DR)); v.SetNet(net); b.Add(v); added += 1
            else:
                warn.append(q)
    b.Save(P(d))
    print(f'ortakdelik: {moved} tel ucu pede tasindi, {len(rm)} delik silindi, {len(stubs)} saplama silindi; delik 1,2 mm: {big}; dal noktasina delik: {added}; uyari: {warn}')


# ---------------------------------------------------------------- istatistik
def cmd_istatistik(d):
    b = load(d)
    hist = {}
    total = 0.0
    minw = 99
    jump = []
    for t in b.GetTracks():
        if t.Type() != pcbnew.PCB_TRACE_T:
            continue
        L = TM(t.GetLength())
        if t.GetLayer() == pcbnew.F_Cu:
            jump.append((t.GetNetname(), xy(t.GetStart()), xy(t.GetEnd()), round(L, 1)))
            continue
        w = round(TM(t.GetWidth()), 2)
        hist[w] = hist.get(w, 0) + L
        total += L
        minw = min(minw, w)
    vias = [xy(v.GetPosition()) for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
    bb = b.GetBoardEdgesBoundingBox()
    # sabit genişlik denetimi: ağın genişliğinden farklı alt iz (V2 -> U1.6 son parçası 2,0 istisna)
    u16 = [p for p in b.GetPads() if p.GetParentFootprint().GetReference() == 'U1' and p.GetNumber() == '6']
    dar = []
    for t in b.GetTracks():
        if t.Type() != pcbnew.PCB_TRACE_T or t.GetLayer() != pcbnew.B_Cu or t.GetNetname() == 'GND' or t.IsLocked():
            continue
        w = round(TM(t.GetWidth()), 2); n = t.GetNetname()
        hedef = net_w(n)
        if n == '/V2' and u16 and (u16[0].HitTest(t.GetStart()) or u16[0].HitTest(t.GetEnd())):
            hedef = 2.0
        if abs(w - hedef) > 0.01:
            dar.append((n, w, round(TM(t.GetLength()), 1)))
    st = {
        'dar_iz': len(dar), 'dar_iz_liste': dar[:30],
        'kart_mm': [round(TM(bb.GetWidth()) - 0.1, 1), round(TM(bb.GetHeight()) - 0.1, 1)],
        'alt_iz_toplam_mm': round(total, 1),
        'en_ince_iz_mm': minw,
        'genislik_dagilimi_yuzde': {str(k): round(100 * v / total, 1) for k, v in sorted(hist.items())} if total else {},
        'ust_tel_parcasi': len(jump),
        'tel_toplam_mm': round(sum(j[3] for j in jump), 1),
        'gecis_deligi': len(vias),
        'teller': jump,
    }
    json.dump(st, open(os.path.join(d, 'istatistik.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in st.items() if k != 'teller'}, ensure_ascii=False))


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'al':
        cmd_al(sys.argv[2], sys.argv[3])
    elif c == 'teller':
        cmd_teller(sys.argv[2])
    elif c == 'genislet':
        cmd_genislet(sys.argv[2])
    elif c == 'kaplama':
        cmd_kaplama(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else float(os.environ.get('KAPLAMA_MIN', '1.5')))
    elif c == 'tamamla':
        cmd_tamamla(sys.argv[2], len(sys.argv) > 3 and sys.argv[3] == 'gndsiz')
    elif c == 'istatistik':
        cmd_istatistik(sys.argv[2])
    elif c == 'buda':
        cmd_buda(sys.argv[2])
    elif c == 'itele':
        cmd_itele(sys.argv[2])
    elif c == 'genislet2':
        cmd_genislet2(sys.argv[2])
    elif c == 'sabitle':
        cmd_sabitle(sys.argv[2])
    elif c == 'ovalucu':
        cmd_ovalucu(sys.argv[2])
    elif c == 'ortakdelik':
        cmd_ortakdelik(sys.argv[2])
