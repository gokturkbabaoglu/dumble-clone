#!/usr/bin/env python3
"""Ped/geçiş deliği–iz birleşimlerine damla (teardrop) bakır ekler: el yapımı kartta izin pedden
kopmasını önler. DRC'de sorun çıkaran damlalar silinir, sonra GND kaplaması yeniden dökülür.
damla.py KLASOR"""
import json, math, os, subprocess, sys
import pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import point_in_poly
MM, TM = pcbnew.FromMM, pcbnew.ToMM
d = sys.argv[1]
pcb = os.path.join(d, 'amfi_yeni.kicad_pcb')
A = os.path.dirname(os.path.abspath(__file__))
TAG = 'damla'


def xy(v):
    return (TM(v.x), TM(v.y))


def add_drops(b):
    pads = [p for p in b.GetPads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and p.GetNetname()]
    vias = [v for v in b.GetTracks() if v.Type() == pcbnew.PCB_VIA_T]
    tr = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.B_Cu]
    n = 0
    for t in tr:
        w = TM(t.GetWidth())
        for (e, o) in ((xy(t.GetStart()), xy(t.GetEnd())), (xy(t.GetEnd()), xy(t.GetStart()))):
            host = None
            for p in pads:
                if p.GetNetname() != t.GetNetname():
                    continue
                c = xy(p.GetPosition())
                s = p.GetSize(pcbnew.B_Cu)
                if math.dist(c, e) < 0.05:
                    host = (c, min(TM(s.x), TM(s.y)) / 2); break
            if host is None:
                for v in vias:
                    c = xy(v.GetPosition())
                    if v.GetNetname() == t.GetNetname() and math.dist(c, e) < 0.05:
                        host = (c, TM(v.GetWidth(pcbnew.F_Cu)) / 2); break
            if host is None:
                continue
            c, rp = host
            L = math.dist(c, o)
            if w > 1.9 * rp * 0.95 or L < rp + 1.2:
                continue
            ux, uy = (o[0] - c[0]) / L, (o[1] - c[1]) / L
            px, py = -uy, ux
            hw = w / 2
            Lt = rp + min(2.2, 0.5 * (L - rp))
            ra = rp * 0.85
            pts = []
            # iki yanda içbükey eğri (karesel Bezier): ped kenarı -> iz kenarı
            for side in (1, -1):
                P0 = (c[0] + px * ra * side + ux * 0.2, c[1] + py * ra * side + uy * 0.2)
                P2 = (c[0] + ux * Lt + px * hw * side, c[1] + uy * Lt + py * hw * side)
                C = (c[0] + ux * (rp + 0.3) + px * hw * side, c[1] + uy * (rp + 0.3) + py * hw * side)
                seg = []
                for k in range(7):
                    s_ = k / 6
                    seg.append(((1 - s_) ** 2 * P0[0] + 2 * (1 - s_) * s_ * C[0] + s_ ** 2 * P2[0],
                                (1 - s_) ** 2 * P0[1] + 2 * (1 - s_) * s_ * C[1] + s_ ** 2 * P2[1]))
                pts += seg if side == 1 else seg[::-1]
            pts = pts[:7] + pts[7:]
            # kapanış: ped merkezinden geçerek
            poly = pts + [c]
            sh = pcbnew.PCB_SHAPE(b)
            sh.SetShape(pcbnew.SHAPE_T_POLY)
            sh.SetPolyPoints([pcbnew.VECTOR2I(MM(x), MM(y)) for x, y in poly])
            sh.SetLayer(pcbnew.B_Cu); sh.SetFilled(True); sh.SetWidth(0)
            sh.SetNet(t.GetNet())
            b.Add(sh)
            n += 1
    return n


def drops(b):
    return [g for g in b.GetDrawings() if g.GetClass() == 'PCB_SHAPE' and g.GetLayer() == pcbnew.B_Cu and g.GetShape() == pcbnew.SHAPE_T_POLY]


def main():
    b = pcbnew.LoadBoard(pcb)
    for g in drops(b):
        b.Remove(g)
    b.Save(pcb)
    b = pcbnew.LoadBoard(pcb)
    n = add_drops(b)
    b.Save(pcb)
    subprocess.run([sys.executable, os.path.join(A, 'islem.py'), 'kaplama', d], capture_output=True)
    removed = 0
    for it in range(5):
        rep = os.path.join(d, 'drc_damla.json')
        subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '-o', rep, pcb], capture_output=True)
        j = json.load(open(rep))
        bad = set()
        for v in j['violations']:
            if v['type'].startswith('silk'):
                continue
            for i in v['items']:
                if 'Polygon' in i['description'] or 'polygon' in i['description']:
                    bad.add(i['uuid'])
        if not bad:
            break
        b = pcbnew.LoadBoard(pcb)
        for g in drops(b):
            if g.m_Uuid.AsString() in bad:
                b.Remove(g); removed += 1
        b.Save(pcb)
        subprocess.run([sys.executable, os.path.join(A, 'islem.py'), 'kaplama', d], capture_output=True)
    print(f'damla: {n} eklendi, {removed} DRC nedeniyle silindi')


main()
