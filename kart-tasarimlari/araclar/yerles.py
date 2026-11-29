#!/usr/bin/env python3
"""Tek yüz için yerleşim iyileştirme (benzetimli tavlama).

yerles.py KART_bos.kicad_pcb GIRIS.json CIKIS.json [iterasyon] [tohum] [hareket_yaricapi]

Amaç: ağ başına en kısa yayılan ağaç (MST) çizgilerinin birbirini kesmesini ve başka ağın pedinin
üstünden geçmesini azaltmak (tek yüzde her kesişme = tel ya da dolambaç).
Hareketler: 180°/90° döndürme, aynı ayak izli iki parçanın yer değişimi, küçük kaydırma.
Sabit: ön panel parçaları, vida delikleri, U2 (soğutucu arka kenarda), TB1/TB2.
"""
import json, math, os, random, sys
import pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import seg_intersect, seg_pt

FIXED = {'J1', 'RV4', 'RV1', 'RV2', 'RV3', 'J2', 'D2', 'MH1', 'MH2', 'MH3', 'MH4', 'MH5', 'U2'}
TM = pcbnew.ToMM
W_GND = float(os.environ.get('W_GND', '0.35'))
K_CROSS = float(os.environ.get('K_CROSS', '10'))
NET_W = {kv.split('=')[0]: float(kv.split('=')[1]) for kv in os.environ.get('NET_W', '').split(';') if '=' in kv}
ROT_FIXED = {'TB1', 'TB2'} | set(x for x in os.environ.get('ROT_SABIT', '').split(',') if x)
MOVABLE = set(os.environ['MOVABLE'].split(',')) if os.environ.get('MOVABLE') else None  # klemens tel ağzı özgün yönde kalsın
K_THRU = float(os.environ.get('K_THRU', '6'))
# Sinyal koruma: hassas giriş ağları ile güç/hoparlör ağlarının MST çizgileri arası mesafe < SIG_D ise ceza
SENS = {'Net-(J1-PadT)', 'Net-(Q1-G)', 'Net-(P2-Pin_1)', 'Net-(U2-+)', 'Net-(Q1-S)'}
NOISY = {'/V12', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)', 'Net-(C25-Pad2)',
         'Net-(TB2-Pin_1)', 'Net-(J2-PadS)'}
K_SIG = float(os.environ.get('K_SIG', '3'))
SIG_D = float(os.environ.get('SIG_D', '8'))
# Güç GND'si: bu pedler arası MST ayrı bir "ağ" gibi ağır ağırlıkla sayılır (kesişme = güç teli demek)
GUC_GND = set(x for x in os.environ.get('GUC_GND', '').split(',') if x)
W_GUC = float(os.environ.get('W_GUC', '4'))
# 2. adım: sinyal akışı bölgeleri {ref: [x0, y0, x1, y1]} — parça merkezi dışarı çıktıkça mm başına K_BOLGE ceza
BOLGE = json.load(open(os.environ['BOLGE'])) if os.environ.get('BOLGE') else {}
K_BOLGE = float(os.environ.get('K_BOLGE', '20'))
K_RAY = float(os.environ.get('K_RAY', '0'))
YASAK = [tuple(float(v) for v in b_.split(',')) for b_ in os.environ.get('YASAK', '').split(';') if b_.count(',') == 3]   # parça giremez (tel koridoru)
RAY_TERS = os.environ.get('RAY_TERS', '0') == '1'
RAY_Y0, RAY_Y1 = float(os.environ.get('RAY_Y0', '10')), float(os.environ.get('RAY_Y1', '126'))
for _n in SENS:
    NET_W.setdefault(_n, 2.0)


def segdist(a, b, c, d):
    if seg_intersect(a, b, c, d):
        return 0.0
    return min(seg_pt(*a, *b, *c), seg_pt(*a, *b, *d), seg_pt(*c, *d, *a), seg_pt(*c, *d, *b))


def rot(p, a):
    r = math.radians(a)
    c, s = math.cos(r), math.sin(r)
    # KiCad: y aşağı, açı saat yönünün tersi (ekranda)
    return (p[0] * c + p[1] * s, -p[0] * s + p[1] * c)


class Part:
    pass


def load(pcb, pl):
    b = pcbnew.LoadBoard(pcb)
    parts = {}
    for f in b.GetFootprints():
        p = Part(); p.ref = f.GetReference()
        a0 = f.GetOrientationDegrees()
        pos = f.GetPosition()
        p.x, p.y, p.a = TM(pos.x), TM(pos.y), a0
        p.fp = str(f.GetFPID().GetLibItemName())
        # yerel (0°) ped konumları
        p.pads = []
        p.gpads = []
        for pd in f.Pads():
            q = pd.GetPosition()
            if f'{p.ref}.{pd.GetNumber()}' in GUC_GND:
                p.gpads.append(rot((TM(q.x) - p.x, TM(q.y) - p.y), -a0))
            d = (TM(q.x) - p.x, TM(q.y) - p.y)
            p.pads.append((rot(d, -a0), pd.GetNetname(), max(TM(pd.GetSize(pcbnew.B_Cu).x), TM(pd.GetSize(pcbnew.B_Cu).y)) / 2))
        # yerel courtyard kutusu
        xs, ys = [], []
        for g in f.GraphicalItems():
            if g.GetLayer() == pcbnew.F_CrtYd:
                bb = g.GetBoundingBox()
                for (cx, cy) in ((bb.GetLeft(), bb.GetTop()), (bb.GetRight(), bb.GetBottom()), (bb.GetLeft(), bb.GetBottom()), (bb.GetRight(), bb.GetTop())):
                    l = rot((TM(cx) - p.x, TM(cy) - p.y), -a0)
                    xs.append(l[0]); ys.append(l[1])
        # pedler de kutuya girsin (büyütülmüş pedler courtyard dışına taşabiliyor) -> ped-ped boşluğu >= margin
        for (l, n, r) in p.pads:
            xs += [l[0] - r - 0.1, l[0] + r + 0.1]; ys += [l[1] - r - 0.1, l[1] + r + 0.1]
        p.box = (min(xs), min(ys), max(xs), max(ys))
        p.fixed = p.ref in FIXED or (MOVABLE is not None and p.ref not in MOVABLE)
        p.rotfix = p.ref in ROT_FIXED
        parts[p.ref] = p
    bb = b.GetBoardEdgesBoundingBox()
    edge = (TM(bb.GetLeft()) + 0.05, TM(bb.GetTop()) + 0.05, TM(bb.GetRight()) - 0.05, TM(bb.GetBottom()) - 0.05)
    return parts, edge


def world_box(p, x=None, y=None, a=None):
    x = p.x if x is None else x; y = p.y if y is None else y; a = p.a if a is None else a
    pts = [rot(c, a) for c in ((p.box[0], p.box[1]), (p.box[2], p.box[1]), (p.box[2], p.box[3]), (p.box[0], p.box[3]))]
    return (x + min(c[0] for c in pts), y + min(c[1] for c in pts), x + max(c[0] for c in pts), y + max(c[1] for c in pts))


def pads_world(p):
    out = []
    for (l, n, r) in p.pads:
        q = rot(l, p.a)
        out.append((p.x + q[0], p.y + q[1], n, r, p.ref))
    return out


def mst(pts):
    n = len(pts)
    if n < 2:
        return []
    inT = [False] * n; d = [1e18] * n; par = [-1] * n; d[0] = 0
    edges = []
    for _ in range(n):
        u = min((i for i in range(n) if not inT[i]), key=lambda i: d[i])
        inT[u] = True
        if par[u] >= 0:
            edges.append((par[u], u))
        for v in range(n):
            if not inT[v]:
                dd = (pts[u][0] - pts[v][0]) ** 2 + (pts[u][1] - pts[v][1]) ** 2
                if dd < d[v]:
                    d[v] = dd; par[v] = u
    return edges


GSTAT = {'kesisme': 0, 'govde': 0}


def cost(parts):
    GSTAT['kesisme'] = 0; GSTAT['govde'] = 0
    pads = []
    for p in parts.values():
        pads += pads_world(p)
    bynet = {}
    for pd in pads:
        if pd[2] and not pd[2].startswith('unconnected'):
            bynet.setdefault(pd[2], []).append(pd)
    E = []
    total = 0.0
    for n, pl in bynet.items():
        w = W_GND if n == 'GND' else NET_W.get(n, 1.0)
        for i, j in mst(pl):
            a, c = pl[i], pl[j]
            L = math.hypot(a[0] - c[0], a[1] - c[1])
            total += L * w
            E.append(((a[0], a[1]), (c[0], c[1]), n, w, min(a[0], c[0]), min(a[1], c[1]), max(a[0], c[0]), max(a[1], c[1])))
    if GUC_GND:
        gp = []
        for p in parts.values():
            for l in p.gpads:
                q = rot(l, p.a); gp.append((p.x + q[0], p.y + q[1]))
        for i, j in mst(gp):
            a, c = gp[i], gp[j]
            total += math.hypot(a[0] - c[0], a[1] - c[1]) * W_GUC
            E.append((a, c, 'GND', W_GUC, min(a[0], c[0]), min(a[1], c[1]), max(a[0], c[0]), max(a[1], c[1])))
        # gövde engelleri: aynı parçanın yakın pedleri arası (arasından 2 mm iz geçmez) — yalnız güç GND kenarlarıyla kesişir
        G = [e for e in E if e[3] == W_GUC and e[2] == 'GND']
        for p in parts.values():
            if len(p.pads) < 2 or p.ref.startswith('MH'):
                continue
            pw = pads_world(p)
            for i in range(len(pw)):
                for j in range(i + 1, len(pw)):
                    a, c = pw[i], pw[j]
                    if a[2] == 'GND' or c[2] == 'GND':
                        continue
                    if math.hypot(a[0] - c[0], a[1] - c[1]) - a[3] - c[3] < 3.6:
                        for g in G:
                            if g[6] < min(a[0], c[0]) or max(a[0], c[0]) < g[4] or g[7] < min(a[1], c[1]) or max(a[1], c[1]) < g[5]:
                                continue
                            if seg_intersect(g[0], g[1], (a[0], a[1]), (c[0], c[1])):
                                total += W_GUC * K_CROSS * 0.5 / 0.04   # kesişme cezasıyla aynı mertebe
                                GSTAT['govde'] += 1
    cross = 0.0
    for i in range(len(E)):
        ei = E[i]
        for k in range(i + 1, len(E)):
            ek = E[k]
            if ei[2] == ek[2] or ei[6] < ek[4] or ek[6] < ei[4] or ei[7] < ek[5] or ek[7] < ei[5]:
                continue
            if seg_intersect(ei[0], ei[1], ek[0], ek[1]):
                cross += ei[3] * ek[3]
                if GUC_GND and (ei[3] == W_GUC or ek[3] == W_GUC):
                    GSTAT['kesisme'] += 1
    thru = 0.0
    for e in E:
        for pd in pads:
            if pd[2] == e[2]:
                continue
            if pd[0] < e[4] - 2 or pd[0] > e[6] + 2 or pd[1] < e[5] - 2 or pd[1] > e[7] + 2:
                continue
            if seg_pt(*e[0], *e[1], pd[0], pd[1]) < pd[3] + 0.9:
                thru += e[3]
    sig = 0.0
    if K_SIG > 0:
        se = [e for e in E if e[2] in SENS]
        ne = [e for e in E if e[2] in NOISY]
        for a in se:
            for c in ne:
                if a[4] > c[6] + SIG_D or c[4] > a[6] + SIG_D or a[5] > c[7] + SIG_D or c[5] > a[7] + SIG_D:
                    continue
                sig += max(0.0, SIG_D - segdist(a[0], a[1], c[0], c[1]))
    # tüm parçalar arası çakışma cezası
    boxes = [world_box(p) for p in parts.values()]
    ov = 0
    for i in range(len(boxes)):
        a = boxes[i]
        for k in range(i + 1, len(boxes)):
            c = boxes[k]
            if a[0] < c[2] + 0.5 and c[0] < a[2] + 0.5 and a[1] < c[3] + 0.5 and c[1] < a[3] + 0.5:
                ov += 1
    for a in boxes:
        for c in YASAK:
            if a[0] < c[2] and c[0] < a[2] and a[1] < c[3] and c[1] < a[3]:
                ov += 1
    zon = 0.0
    if K_RAY > 0:   # ray düzeni: GND pedleri aşağı (ön panel GND rayı), besleme pedleri yukarı (besleme rayı)
        for pd in pads:
            g_ = pd[2] == 'GND'; v_ = pd[2] in ('/V12', '/V2', '/V3')
            if RAY_TERS:   # Fender/Dumble tipi: GND barası üstte, beslemeler aşağıda sinyal tarafında
                g_, v_ = v_, g_
            if g_:
                zon += K_RAY / K_BOLGE * max(0.0, RAY_Y1 - pd[1]) / 10.0
            elif v_:
                zon += K_RAY / K_BOLGE * max(0.0, pd[1] - RAY_Y0) / 10.0
    if BOLGE:
        for r_, (zx0, zy0, zx1, zy1) in BOLGE.items():
            q = parts.get(r_)
            if q is None:
                continue
            zon += max(0.0, zx0 - q.x) + max(0.0, q.x - zx1) + max(0.0, zy0 - q.y) + max(0.0, q.y - zy1)
    return cross * K_CROSS + thru * K_THRU + total * 0.04 + ov * 500 + sig * K_SIG + zon * K_BOLGE, cross, thru, total


def legal(parts, p, edge, x, y, a, margin=1.0):
    bx = world_box(p, x, y, a)
    if bx[0] < edge[0] + 1.2 or bx[1] < edge[1] + 1.2 or bx[2] > edge[2] - 1.2 or bx[3] > edge[3] - 0.2:
        if not p.fixed:
            return False
    for q in parts.values():
        if q is p:
            continue
        qb = world_box(q)
        if bx[0] < qb[2] + margin and qb[0] < bx[2] + margin and bx[1] < qb[3] + margin and qb[1] < bx[3] + margin:
            return False
    return True


def main(pcb, pin, pout, iters=4000, seed=1, rad=4.0):
    random.seed(seed)
    parts, edge = load(pcb, pin)
    movable = [p for p in parts.values() if not p.fixed]
    u2 = parts.get('U2')
    # yasallaştır: çakışan hareketli parçayı en yakın boş yere (spiral arama) taşı
    nleg = 0
    for p in sorted(movable, key=lambda q: -(q.box[2] - q.box[0]) * (q.box[3] - q.box[1])):
        if legal(parts, p, edge, p.x, p.y, p.a):
            continue
        found = None
        for r10 in range(1, 400):
            rr = r10 * 0.5
            for k in range(max(8, int(rr * 4))):
                ang = 2 * math.pi * k / max(8, int(rr * 4))
                nx = round((p.x + rr * math.cos(ang)) * 2) / 2; ny = round((p.y + rr * math.sin(ang)) * 2) / 2
                for na in ([p.a] if p.rotfix else [p.a, (p.a + 90) % 360]):
                    if legal(parts, p, edge, nx, ny, na):
                        found = (nx, ny, na); break
                if found:
                    break
            if found:
                break
        if found:
            p.x, p.y, p.a = found; nleg += 1
    print('yasallastirilan', nleg)
    cur, c0, t0, l0 = cost(parts)
    print(f'baslangic: maliyet {cur:.1f} kesisme {c0:.1f} pedustu {t0:.1f} uzunluk {l0:.0f}', flush=True)
    best = cur
    best_state = {r: (p.x, p.y, p.a) for r, p in parts.items()}
    T0 = float(os.environ.get('T0', '30'))
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.3
        R = max(1.5, rad * (1 - it / iters))
        mv = random.random()
        p = random.choice(movable)
        old = [(p, p.x, p.y, p.a)]
        if u2 is not None and random.random() < 0.03:
            p = u2; old = [(p, p.x, p.y, p.a)]
            nx = round((p.x + random.uniform(-min(R, 8), min(R, 8))) * 2) / 2
            p.fixed = False
            okk = legal(parts, p, edge, nx, p.y, p.a)
            p.fixed = True
            if not okk:
                continue
            p.x = nx
        elif mv < 0.5 and p.rotfix:
            continue
        elif mv < 0.35:
            na = (p.a + 180) % 360
            if not legal(parts, p, edge, p.x, p.y, na):
                continue
            p.a = na
        elif mv < 0.5:
            na = (p.a + random.choice((90, 270))) % 360
            if not legal(parts, p, edge, p.x, p.y, na):
                continue
            p.a = na
        elif mv < 0.7:
            same = [q for q in movable if q is not p and q.fp == p.fp]
            if not same:
                continue
            q = random.choice(same)
            old.append((q, q.x, q.y, q.a))
            p.x, q.x = q.x, p.x; p.y, q.y = q.y, p.y; p.a, q.a = q.a, p.a
            okk = legal(parts, p, edge, p.x, p.y, p.a) and legal(parts, q, edge, q.x, q.y, q.a)
            if not okk:
                for (r, x, y, a) in old:
                    r.x, r.y, r.a = x, y, a
                continue
        else:
            nx = p.x + random.uniform(-R, R); ny = p.y + random.uniform(-R, R)
            nx = round(nx * 2) / 2; ny = round(ny * 2) / 2
            if not legal(parts, p, edge, nx, ny, p.a):
                continue
            p.x, p.y = nx, ny
        new, c, t, l = cost(parts)
        if new <= cur or random.random() < math.exp((cur - new) / T):
            cur = new
            if new < best:
                best = new
                best_state = {r: (q.x, q.y, q.a) for r, q in parts.items()}
        else:
            for (r, x, y, a) in old:
                r.x, r.y, r.a = x, y, a
        if it % 500 == 0:
            print(f'{it}: cur {cur:.1f} best {best:.1f}', flush=True)
    for r, (x, y, a) in best_state.items():
        parts[r].x, parts[r].y, parts[r].a = x, y, a
    fc, c, t, l = cost(parts)
    print(f'son: maliyet {fc:.1f} kesisme {c:.1f} pedustu {t:.1f} uzunluk {l:.0f}')
    if GUC_GND:
        print(f"guc GND: kesisme {GSTAT['kesisme']} govde {GSTAT['govde']}")
    out = json.load(open(pin))
    for r, p in parts.items():
        out[r] = [round(p.x, 3), round(p.y, 3), round(p.a, 1)]
    json.dump(out, open(pout, 'w'), indent=0)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4000,
         int(sys.argv[5]) if len(sys.argv) > 5 else 1, float(sys.argv[6]) if len(sys.argv) > 6 else 4.0)
