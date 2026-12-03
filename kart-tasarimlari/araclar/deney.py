#!/usr/bin/env python3
"""Yerleşim ölçek / iz genişliği deneyi.
deney.py AD SY SX W_DEF W_GUC GECIS COST [taban_yerlesim.json]
Ön panel parçaları (y=126 sırası) sabit; diğerleri ön kenardan arkaya SY ile,
merkezden yana SX ile ölçeklenir. Sonuç: deney/AD/ozet.txt
"""
import json, os, re, subprocess, sys
import pcbnew
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19', 'amfi_yeni.kicad_pcb')
PANEL = {'J1', 'RV4', 'RV1', 'RV2', 'RV3', 'J2', 'D2'}
FRONT, CX = 126.0, 122.5

def placement(sy, sx, base):
    b = pcbnew.LoadBoard(SRC)
    pl = {}
    for f in b.GetFootprints():
        r = f.GetReference()
        x, y, a = pcbnew.ToMM(f.GetPosition().x), pcbnew.ToMM(f.GetPosition().y), f.GetOrientationDegrees()
        if r in base:
            x, y, a = base[r]
        if r not in PANEL:
            y = FRONT - (FRONT - y) * sy
            x = CX + (x - CX) * sx
        pl[r] = [round(x, 3), round(y, 3), a]
    back = FRONT - 96 * sy
    half = 92.5 * sx
    pl['_kenar'] = [round(CX - half, 2), round(back, 2), round(CX + half, 2), FRONT]
    return pl

def main():
    ad, sy, sx, wd, wg, gecis, cost = sys.argv[1], *map(float, sys.argv[2:6]), int(sys.argv[6]), sys.argv[7]
    base = json.load(open(sys.argv[8])) if len(sys.argv) > 8 else {}
    d = os.path.join(ROOT, 'deney', ad); os.makedirs(d, exist_ok=True)
    pj = os.path.join(d, 'yerlesim.json')
    json.dump(placement(sy, sx, base), open(pj, 'w'))
    env = dict(os.environ, W_DEF=str(wd), W_GUC=str(wg), W_INCE='1.5')
    py = sys.executable; A = os.path.join(ROOT, 'araclar')
    subprocess.run([py, os.path.join(A, 'kur.py'), d, pj], env=env, check=True, capture_output=True)
    subprocess.run([py, os.path.join(A, 'yonlendir.py'), 'export', d], check=True, capture_output=True)
    subprocess.run([py, os.path.join(A, 'yonlendir.py'), 'run', d, cost, str(gecis), '1'], check=True, capture_output=True)
    log = open(os.path.join(d, 'route', f'c{float(cost)}.log')).read()
    m = re.findall(r'vias (\d+) -> (\d+), incomplete connections (\d+) -> (\d+), clearance violations (\d+) -> (\d+)', log)
    best = re.findall(r'\((\d+) unrouted and (\d+) violations\)', log)
    s = f'{ad} sy={sy} sx={sx} wd={wd} wg={wg} son: ' + (f'via={m[-1][1]} eksik={m[-1][3]} ihlal={m[-1][5]}' if m else 'yok') + \
        f' | gecis_min_eksik={min(int(u) for u, v in best) if best else "?"}'
    open(os.path.join(d, 'ozet.txt'), 'w').write(s + '\n')
    print(s, flush=True)

if __name__ == "__main__":
    main()
