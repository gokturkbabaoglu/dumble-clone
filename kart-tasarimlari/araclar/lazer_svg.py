#!/usr/bin/env python3
"""Lazer / baskı çıktılarının hepsi: lazer_svg.py KART.kicad_pcb [CIKTI_KLASORU]

KiCad'in kendi SVG'si yolları "kalın çizgi" (stroke) olarak yazar; lazer programı
çizginin orta hattından geçer. Bu betik B.Cu bakırını gerçek poligonlara çevirir.
svg/ ve png-1000dpi/ dosyalarında hiç stroke yok: yalnız dolu, evenodd tek path. 1:1, mm.

  svg/          {negatif,pozitif}-{aynali,aynasiz}[-delikli].svg
  png-1000dpi/  aynı adlarla 1 bit PNG, 1000 dpi bilgisi gömülü
  izolasyon/    izolasyon-{aynali,aynasiz}.svg : bakır kenarından dışa 0,1 mm arayla
                halkalar (çizgi modu / Line için; ~1 mm boşluk açar)
"""
import os, sys, math, subprocess, shutil
import pcbnew

M = pcbnew.FromMM
MAXERR = M(0.005)
DRILL_DOT = 0.6          # mm, matkap kılavuz noktası
ISO_STEP = 0.1           # mm, izolasyon halkaları arası (≈ ışın genişliği)
ISO_WIDTH = 1.0          # mm, izolasyonun toplam genişliği
DPI = 1000

pcb = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(pcb)), 'lazer')
for sub in ('svg', 'png-1000dpi', 'izolasyon'):
    os.makedirs(os.path.join(out, sub), exist_ok=True)

b = pcbnew.LoadBoard(pcb)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
L = pcbnew.B_Cu

# --- bakır ---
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

# --- delik noktaları ---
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


def cp(ps):
    return pcbnew.SHAPE_POLY_SET(ps)


neg = cp(edge); neg.BooleanSubtract(cu); neg.Simplify()
negd = cp(neg); negd.BooleanAdd(holes); negd.Simplify()
pos = cp(cu)
posd = cp(cu); posd.BooleanSubtract(holes); posd.Simplify()

bb = edge.BBox()
x0, y0 = bb.GetX(), bb.GetY()
W, H = pcbnew.ToMM(bb.GetWidth()), pcbnew.ToMM(bb.GetHeight())


def chain_d(ch, mirror):
    pts = []
    for j in range(ch.PointCount()):
        q = ch.CPoint(j)
        x = pcbnew.ToMM(q.x - x0); y = pcbnew.ToMM(q.y - y0)
        if mirror:
            x = W - x
        pts.append('%.4f %.4f' % (x, y))
    return 'M' + ' L'.join(pts) + ' Z'


def poly_d(ps, mirror):
    d = []
    for i in range(ps.OutlineCount()):
        d.append(chain_d(ps.Outline(i), mirror))
        for h in range(ps.HoleCount(i)):
            d.append(chain_d(ps.Hole(i, h), mirror))
    return ' '.join(d)


def svg_doc(body):
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" width="%.4fmm" height="%.4fmm" viewBox="0 0 %.4f %.4f">\n%s\n</svg>\n'
            % (W, H, W, H, body))


def write_fill(name, ps, mirror):
    p = os.path.join(out, 'svg', name + '.svg')
    open(p, 'w').write(svg_doc('<path fill="#000000" stroke="none" fill-rule="evenodd" d="%s"/>' % poly_d(ps, mirror)))
    png = os.path.join(out, 'png-1000dpi', name + '.png')
    tmp = png + '.tmp.png'
    subprocess.run(['rsvg-convert', '-d', str(DPI), '-p', str(DPI), '-b', 'white', p, '-o', tmp], check=True)
    subprocess.run(['magick', tmp, '-threshold', '50%', '-type', 'bilevel',
                    '-units', 'PixelsPerInch', '-density', str(DPI), png], check=True)
    os.remove(tmp)
    print('  ' + name)


for kind, base, based in (('negatif', neg, negd), ('pozitif', pos, posd)):
    for mir, mname in ((True, 'aynali'), (False, 'aynasiz')):
        write_fill('%s-%s' % (kind, mname), base, mir)
        write_fill('%s-%s-delikli' % (kind, mname), based, mir)

# --- izolasyon halkaları (çizgi modu) ---
rings = []
n = int(round(ISO_WIDTH / ISO_STEP))
for k in range(n):
    off = ISO_STEP / 2 + k * ISO_STEP          # ışın merkezi: ilk halka kenardan yarım ışın dışarıda
    r = cp(cu)
    r.Inflate(M(off), pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, MAXERR)
    r.BooleanIntersection(edge)
    r.Simplify()
    rings.append(r)
for mir, mname in ((True, 'aynali'), (False, 'aynasiz')):
    body = '<path fill="none" stroke="#000000" stroke-width="0.05" d="%s"/>' % ' '.join(poly_d(r, mir) for r in rings)
    open(os.path.join(out, 'izolasyon', 'izolasyon-%s.svg' % mname), 'w').write(svg_doc(body))
    print('  izolasyon-' + mname)
tot = 0
for r in rings:
    for i in range(r.OutlineCount()):
        tot += r.Outline(i).Length()
        for h in range(r.HoleCount(i)):
            tot += r.Hole(i, h).Length()
print('Kart: %.2f x %.2f mm, izolasyon toplam çizgi %.1f m -> %s' % (W, H, pcbnew.ToMM(tot) / 1000, out))
