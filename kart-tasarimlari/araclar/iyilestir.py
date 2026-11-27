#!/usr/bin/env python3
"""Uzun/kıvrık telleri tek tek söküp yeniden bağlamayı dener; daha kısa ve DRC temizse tutar.
iyilestir.py KLASOR
"""
import sys, os, json, shutil, subprocess, math
A = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable; NAME = 'amfi_yeni'
d = sys.argv[1]

def run(*a):
    r = subprocess.run([PY] + list(a), capture_output=True, text=True)
    return r.returncode, '\n'.join(l for l in (r.stdout + r.stderr).splitlines() if 'swig' not in l and 'Warn' not in l)

def wires(pcb):
    import pcbnew
    b = pcbnew.LoadBoard(pcb); out = {}
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu:
            out[t.GetNetname()] = out.get(t.GetNetname(), 0) + pcbnew.ToMM(t.GetLength())
    return out

def drc(dd):
    rep = os.path.join(dd, 'drc.json')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--schematic-parity', '--format', 'json', '--severity-error', '--severity-warning', '-o', rep, os.path.join(dd, NAME + '.kicad_pcb')], capture_output=True)
    j = json.load(open(rep))
    return len([v for v in j['violations'] if not v['type'].startswith('silk')]), len(j['unconnected_items']), len(j['schematic_parity'])

def total_score(w):
    return sum(w.values())

cur = wires(os.path.join(d, NAME + '.kicad_pcb'))
print('baslangic tel uzunlugu', round(total_score(cur), 1), {k: round(v, 1) for k, v in sorted(cur.items(), key=lambda x: -x[1])})
for net, L in sorted(cur.items(), key=lambda x: -x[1]):
    if net == 'GND' or L < 9:
        continue
    t = d + '_try'
    if os.path.exists(t):
        shutil.rmtree(t)
    shutil.copytree(d, t)
    code = f'''
import pcbnew
p={os.path.join(t, NAME + '.kicad_pcb')!r}; b=pcbnew.LoadBoard(p)
for z in [z for z in b.Zones() if not z.GetIsRuleArea()]:
    b.Remove(z)
for x in [x for x in b.GetTracks() if x.GetNetname()=={net!r} and (x.Type()==pcbnew.PCB_VIA_T or x.GetLayer()==pcbnew.F_Cu)]:
    b.Remove(x)
b.Save(p)
print('silindi')
'''
    rr = subprocess.run([PY, '-c', code], capture_output=True, text=True)
    if 'silindi' not in rr.stdout:
        print(net, 'silme basarisiz', rr.returncode); shutil.rmtree(t); continue
    run(os.path.join(A, 'islem.py'), 'tamamla', t, 'gndsiz')
    run(os.path.join(A, 'islem.py'), 'kaplama', t)
    run(os.path.join(A, 'islem.py'), 'tamamla', t)
    run(os.path.join(A, 'islem.py'), 'buda', t)
    v, u, par = drc(t)
    if u:
        # hedefli tel dene (ağın herhangi bir pininden)
        pass
    nw = wires(os.path.join(t, NAME + '.kicad_pcb'))
    ok = v == 0 and u == 0 and par == 0 and total_score(nw) < total_score(cur) - 0.5
    print(net, 'eski', round(L, 1), '-> yeni', round(nw.get(net, 0), 1), '| toplam', round(total_score(cur), 1), '->', round(total_score(nw), 1), '| drc', v, u, par, 'KABUL' if ok else 'red', flush=True)
    if ok:
        shutil.rmtree(d); shutil.move(t, d); cur = nw
    else:
        shutil.rmtree(t)
run(os.path.join(A, 'islem.py'), 'istatistik', d)
print('son tel uzunlugu', round(total_score(cur), 1), drc(d))
