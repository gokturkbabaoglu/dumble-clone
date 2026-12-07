#!/usr/bin/env python3
"""Tarama (hatch) çıktısı: lazer_tarama.py KART.kicad_pcb [CIKTI_KLASORU]

Bazı lazer programları dolu SVG şeklini yalnız kenarından çizer (Line/çizgi modu).
Bu betik yakılacak alanı yatay paralel çizgilerle doldurur: program hangi modda
olursa olsun çizgilerin hepsini yakar, alan tamamen dolar.

  tarama/negatif-{aynali,aynasiz}[-delikli]-tarama.svg
      bakır OLMAYAN yer = 0,1 mm arayla yatay çizgiler + bakırın çevresinde 1 kontur
      (kontur kenarı düzgün yapar). Çizgiler bakır kenarından yarım ışın (0,05 mm)
      içeride durur, bakır incelmez. Programda CIZGI / Line modu.
"""
import os, sys, math
import pcbnew

M = pcbnew.FromMM
MAXERR = M(0.005)
STEP = float(os.environ.get('TARAMA_ADIM', '0.1'))   # mm, çizgi arası ≈ ışın genişliği
HALF = STEP / 2
DRILL_DOT = 0.6

pcb = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(pcb)), 'lazer')
od = os.path.join(out, 'tarama')
os.makedirs(od, exist_ok=True)

b = pcbnew.LoadBoard(pcb)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
L = pcbnew.B_Cu

cu = pcbnew.SHAPE_POLY_SET()
for t in b.GetTracks():
    if t.IsOnLayer(L):
        t.TransformShapeToPolygon(cu, L, 0, MAXERR, pcbnew.ERROR_INSIDE)
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.IsOnLayer(L):
            p.TransformShapeToPolygon(cu, L, 0, MAXERR, pcbnew.ERROR_INSIDE)
    for g in fp.GraphicalItems():
        if g.GetLayer() == L:
            g.TransformShapeToPolygon(cu, L, 0, MAXERR, pcbnew.ERROR_INSIDE)
for g in b.GetDrawings():
    if g.GetLayer() == L:
        g.TransformShapeToPolygon(cu, L, 0, MAXERR, pcbnew.ERROR_INSIDE)
for z in b.Zones():
    if z.IsOnLayer(L) and not z.GetIsRuleArea():
        cu.BooleanAdd(z.GetFilledPolysList(L))
cu.Simplify()

edge = pcbnew.SHAPE_POLY_SET()
if not b.GetBoardPolygonOutlines(edge, False):
    sys.exit('Edge.Cuts kapalı bir hat değil')
cu.BooleanIntersection(edge)

holes = pcbnew.SHAPE_POLY_SET()
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.GetDrillSize().x > 0:
            c = p.GetPosition(); r = M(DRILL_DOT / 2)
            ch = pcbnew.SHAPE_LINE_CHAIN()
            for k in range(32):
                a = 2 * math.pi * k / 32
                ch.Append(int(c.x + r * math.cos(a)), int(c.y + r * math.sin(a)))
            ch.SetClosed(True)
            holes.AddOutline(ch)

bb = edge.BBox()
x0, y0 = bb.GetX(), bb.GetY()
W, H = pcbnew.ToMM(bb.GetWidth()), pcbnew.ToMM(bb.GetHeight())


def cp(ps):
    return pcbnew.SHAPE_POLY_SET(ps)


def chains(ps):
    """Bütün kapalı halkalar, mm, kart sol üstüne göre."""
    res = []
    for i in range(ps.OutlineCount()):
        lst = [ps.Outline(i)] + [ps.Hole(i, h) for h in range(ps.HoleCount(i))]
        for ch in lst:
            pts = []
            for j in range(ch.PointCount()):
                q = ch.CPoint(j)
                pts.append((pcbnew.ToMM(q.x - x0), pcbnew.ToMM(q.y - y0)))
            if len(pts) > 2:
                res.append(pts)
    return res


def hatch(ps):
    """Even-odd tarama: her y için kesişimleri sırala, çift çift doldur."""
    edges = []
    for pts in chains(ps):
        n = len(pts)
        for k in range(n):
            (ax, ay), (bx, by) = pts[k], pts[(k + 1) % n]
            if ay != by:
                edges.append((ax, ay, bx, by))
    segs = []
    ny = int(H / STEP) + 1
    for r in range(ny):
        y = HALF + r * STEP
        if y > H:
            break
        xs = []
        for ax, ay, bx, by in edges:
            if (ay <= y < by) or (by <= y < ay):
                xs.append(ax + (y - ay) * (bx - ax) / (by - ay))
        xs.sort()
        row = [(xs[i], xs[i + 1]) for i in range(0, len(xs) - 1, 2) if xs[i + 1] - xs[i] > 1e-4]
        if r % 2:                                   # yılan gibi git: boşta gezme az
            row = [(b_, a_) for a_, b_ in reversed(row)]
        segs += [(a_, y, b_) for a_, b_ in row]
    return segs


def write(name, region, contour, mirror):
    fx = (lambda x: W - x) if mirror else (lambda x: x)
    d = []
    for xa, y, xb in hatch(region):
        d.append('M%.4f %.4f H%.4f' % (fx(xa), y, fx(xb)))
    c = []
    for pts in chains(contour):
        c.append('M' + ' L'.join('%.4f %.4f' % (fx(x), y) for x, y in pts) + ' Z')
    body = ('<path fill="none" stroke="#000000" stroke-width="0.05" d="%s"/>\n'
            '<path fill="none" stroke="#000000" stroke-width="0.05" d="%s"/>' % (' '.join(d), ' '.join(c)))
    p = os.path.join(od, name + '.svg')
    open(p, 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n'
                       '<svg xmlns="http://www.w3.org/2000/svg" width="%.4fmm" height="%.4fmm" viewBox="0 0 %.4f %.4f">\n%s\n</svg>\n'
                       % (W, H, W, H, body))
    tot = sum(abs(xb - xa) for xa, _, xb in hatch(region))
    print('  %s  (%d çizgi, %.1f m)' % (name, len(d), tot / 1000))


# yakılacak alan: kart − (bakır + yarım ışın)
cu_g = cp(cu); cu_g.Inflate(M(HALF), pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, MAXERR)
cu_g.BooleanIntersection(edge); cu_g.Simplify()
burn = cp(edge); burn.BooleanSubtract(cu_g); burn.Simplify()
burnd = cp(burn); burnd.BooleanAdd(holes); burnd.Simplify()
cu_gd = cp(cu_g); cu_gd.BooleanSubtract(holes); cu_gd.Simplify()

for mir, mname in ((True, 'aynali'), (False, 'aynasiz')):
    write('negatif-%s-tarama' % mname, burn, cu_g, mir)
    write('negatif-%s-delikli-tarama' % mname, burnd, cu_gd, mir)
print('Kart: %.2f x %.2f mm, adım %.2f mm -> %s' % (W, H, STEP, od))
