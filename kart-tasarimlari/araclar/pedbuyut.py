#!/usr/bin/env python3
"""Kart üstünde ince halkalı pedleri boyuna uzatır (DRC temiz kalanlar tutulur).
pedbuyut.py KLASOR"""
import json, os, subprocess, sys
import pcbnew
MM, TM = pcbnew.FromMM, pcbnew.ToMM
d = sys.argv[1]
pcb = os.path.join(d, 'amfi_yeni.kicad_pcb')
HEDEF = {'U1': (4.0, None), 'TR1': (None, 3.8), 'D2': (None, 3.8), 'J2': None}
DRILL = {'D2': 0.8}


def drc_bad():
    rep = os.path.join(d, 'drc_ped.json')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '-o', rep, pcb], capture_output=True)
    j = json.load(open(rep))
    bad = set()
    for v in j['violations']:
        if v['type'].startswith('silk'):
            continue
        for it in v['items']:
            bad.add(it['description'])
    return j, bad


def unconn():
    # kaplamayı yeniden doldur, bağlantısız say
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'islem.py'), 'kaplama', d], capture_output=True)
    rep = os.path.join(d, 'drc_ped.json')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '--severity-warning', '-o', rep, pcb], capture_output=True)
    return len(json.load(open(rep))['unconnected_items'])


u0 = unconn()
tried = []
b = pcbnew.LoadBoard(pcb)
for f in b.GetFootprints():
    r = f.GetReference()
    if r not in HEDEF or HEDEF[r] is None:
        continue
    for p in f.Pads():
        s = p.GetSize(pcbnew.B_Cu)
        w, h = HEDEF[r]
        old = (s.x, s.y, p.GetDrillSize().x)
        nx = MM(w) if w else s.x
        ny = MM(h) if h else s.y
        p.SetSize(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.VECTOR2I(nx, ny))
        if r in DRILL:
            p.SetDrillSize(pcbnew.VECTOR2I(MM(DRILL[r]), MM(DRILL[r])))
        tried.append((r, p.GetNumber(), old))
b.Save(pcb)
for it in range(4):
    j, bad = drc_bad()
    n = sum(1 for v in j['violations'] if not v['type'].startswith('silk'))
    if n == 0:
        break
    b = pcbnew.LoadBoard(pcb)
    rev = 0
    for f in b.GetFootprints():
        for p in f.Pads():
            key = (f.GetReference(), p.GetNumber())
            for (r, num, old) in tried:
                if (r, num) == key and any(f'{r}' in x and f'Pad {num}' in x for x in bad):
                    p.SetSize(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.VECTOR2I(old[0], old[1]))
                    p.SetDrillSize(pcbnew.VECTOR2I(old[2], old[2])); rev += 1
    b.Save(pcb)
    print('geri alinan', rev, 'ihlal', n)
    if rev == 0:
        print([v['description'] + ' | ' + ' / '.join(i['description'] for i in v['items']) for v in j['violations'] if not v['type'].startswith('silk')][:5])
        break
# bağlantı kontrolü: uzatma kaplama boynunu koparıp ada ayırdıysa parça parça geri al
u1 = unconn()
for ref in sorted({r for (r, n_, o) in tried}):
    if u1 <= u0:
        break
    b = pcbnew.LoadBoard(pcb)
    f = b.FindFootprintByReference(ref)
    for p in f.Pads():
        for (r, num, old) in tried:
            if r == ref and num == p.GetNumber():
                p.SetSize(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.VECTOR2I(old[0], old[1]))
                p.SetDrillSize(pcbnew.VECTOR2I(old[2], old[2]))
    b.Save(pcb)
    u2 = unconn()
    print('baglanti icin geri alindi:', ref, u1, '->', u2)
    u1 = u2
j, bad = drc_bad()
print('son ihlal', sum(1 for v in j['violations'] if not v['type'].startswith('silk')))
