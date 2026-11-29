#!/usr/bin/env python3
"""elleiz.py KLASOR AG GENISLIK "x,y x,y ...;x,y x,y ..." : AG'ın tüm alt izlerini siler, verilen yolları (her ';' bir yol) çizer.
Her yeni parça islem.clearance_ok ile (0,8 mm) denetlenir; biri bile uymazsa kart değişmez."""
import sys, os, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import islem as I
d, net, w, spec = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
b = I.load(d)
olds = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu and t.GetNetname() == net]
obs = [o for o in I.build_obstacles(b, pcbnew.B_Cu) if not (o.kind == 'trk' and o.ref in olds)]
edge = I.edge_box(b)
segs = []
for path in spec.split(';'):
    pts = [tuple(map(float, q.split(','))) for q in path.split()]
    segs += list(zip(pts, pts[1:]))
bad = [(a, c) for a, c in segs if not I.clearance_ok(a, c, w, net, obs, 0.8, edge)]
if bad:
    print('elleiz: BOSLUK YETMIYOR', bad); sys.exit(1)
ni = b.FindNet(net)
for t in olds:
    b.Remove(t)
for a, c in segs:
    t = pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(I.MM(a[0]), I.MM(a[1]))); t.SetEnd(pcbnew.VECTOR2I(I.MM(c[0]), I.MM(c[1])))
    t.SetLayer(pcbnew.B_Cu); t.SetWidth(I.MM(w)); t.SetNet(ni); b.Add(t)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(I.P(d)); print('elleiz:', net, len(olds), 'silindi,', len(segs), 'cizildi')
