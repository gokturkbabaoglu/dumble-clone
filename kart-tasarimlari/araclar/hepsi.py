#!/usr/bin/env python3
"""Bir sürümü baştan sona üretir.
hepsi.py KLASOR YERLESIM.json COSTLAR(6,8,..) GECIS [PARALEL]
Her maliyet için: SES -> teller -> genişlet -> kaplama -> DRC -> istatistik.
En iyisi KLASOR/amfi_yeni.kicad_pcb olur; özet KLASOR/secim.json.
"""
import json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
NAME = 'amfi_yeni'


def sh(*a, env=None):
    r = subprocess.run(list(a), capture_output=True, text=True, env=env)
    if r.returncode != 0:  # pcbnew bazen çıkışta çöküyor: bir kez daha dene
        r = subprocess.run(list(a), capture_output=True, text=True, env=env)
    out = '\n'.join(l for l in (r.stdout + r.stderr).splitlines() if 'Warn' not in l and 'swig' not in l)
    if r.returncode != 0:
        raise RuntimeError(' '.join(a) + '\n' + out[-1500:])
    return out


def drc(d):
    rep = os.path.join(d, 'drc.json')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--schematic-parity', '--format', 'json', '--severity-error',
                    '--severity-warning', '-o', rep, os.path.join(d, NAME + '.kicad_pcb')], capture_output=True)
    j = json.load(open(rep))
    v = j['violations']
    silk = [x for x in v if x['type'].startswith('silk')]
    other = [x for x in v if not x['type'].startswith('silk')]
    types = {}
    for x in other:
        types[x['type']] = types.get(x['type'], 0) + 1
    return {'ihlal': len(other), 'turler': types, 'serigrafi_uyari': len(silk),
            'baglantisiz': len(j['unconnected_items']), 'esleme': len(j['schematic_parity'])}


def finish(d, ses):
    sh(PY, os.path.join(A, 'islem.py'), 'al', d, ses)
    if os.environ.get('SABIT', '0') == '1':
        print(sh(PY, os.path.join(A, 'islem.py'), 'ovalucu', d).strip().splitlines()[-1], flush=True)
    t = sh(PY, os.path.join(A, 'islem.py'), 'teller', d)
    sh(PY, os.path.join(A, 'telkural.py'), 'sil', d)
    tm0 = sh(PY, os.path.join(A, 'islem.py'), 'tamamla', d, 'gndsiz')
    sh(PY, os.path.join(A, 'islem.py'), 'sabitle' if os.environ.get('SABIT', '0') == '1' else os.environ.get('GENISLET', 'genislet2'), d)
    sh(PY, os.path.join(A, 'islem.py'), 'kaplama', d)
    tm = sh(PY, os.path.join(A, 'islem.py'), 'tamamla', d)
    sh(PY, os.path.join(A, 'islem.py'), 'buda', d)
    if os.environ.get('SABIT', '0') == '1':   # v12-final: itele yok, sabit genişlik
        sh(PY, os.path.join(A, 'islem.py'), 'sabitle', d)
    else:
        e2 = dict(os.environ, IT_TUR='6', IT_R='6')
        sh(PY, os.path.join(A, 'islem.py'), 'itele', d, env=e2)
        sh(PY, os.path.join(A, 'islem.py'), 'genislet2', d)
    sh(PY, os.path.join(A, 'islem.py'), 'kaplama', d)
    st = json.loads(sh(PY, os.path.join(A, 'islem.py'), 'istatistik', d).strip().splitlines()[-1])
    r = drc(d)
    r.update(st)
    tk = subprocess.run([PY, os.path.join(A, 'telkural.py'), d], capture_output=True, text=True)
    r['tel_ihlal'] = tk.returncode
    r['teller_ozet'] = t.strip().splitlines()[-1]
    r['tamamla'] = tm0.strip().splitlines()[-1][:200] + ' | ' + tm.strip().splitlines()[-1][:200]
    return r


def score(r):
    thin = sum(v for k, v in r['genislik_dagilimi_yuzde'].items() if float(k) < 2.0)
    if os.environ.get('SABIT', '0') == '1':
        thin = 5 * r.get('dar_iz', 0)
    return (r['baglantisiz'] + r.get('tel_ihlal', 0), r['ihlal'] + r['esleme'], r.get('tel_toplam_mm', 0) + 3 * r['gecis_deligi'] + 2 * thin)


def main(d, pl, costs, passes, par=4):
    if pl != '-':
        sh(PY, os.path.join(A, 'kur.py'), d, pl)
    if passes > 0:  # 0 = yönlendirme yok, var olan SES'lerden yeniden bitir
        sh(PY, os.path.join(A, 'yonlendir.py'), 'export', d)
        sh(PY, os.path.join(A, 'yonlendir.py'), 'run', d, costs, str(passes), str(par))
    res = {}
    for c in costs.split(','):
        ses = os.path.join(d, 'route', f'c{float(c)}.ses')
        if not os.path.exists(ses):
            continue
        try:
            r = finish(d, ses)
        except RuntimeError as e:
            print('hata', c, e); continue
        shutil.copy(os.path.join(d, NAME + '.kicad_pcb'), os.path.join(d, 'route', f'c{float(c)}_son.kicad_pcb'))
        res[c] = r
        print(c, {k: r[k] for k in ('baglantisiz', 'ihlal', 'turler', 'esleme', 'gecis_deligi', 'en_ince_iz_mm', 'genislik_dagilimi_yuzde', 'teller_ozet')}, flush=True)
    if not res:
        print('sonuc yok'); return
    best = min(res, key=lambda c: score(res[c]))
    shutil.copy(os.path.join(d, 'route', f'c{float(best)}_son.kicad_pcb'), os.path.join(d, NAME + '.kicad_pcb'))
    sh(PY, os.path.join(A, 'islem.py'), 'istatistik', d)
    drc(d)
    json.dump({'secilen_cost': best, 'sonuclar': res}, open(os.path.join(d, 'secim.json'), 'w'), indent=1, ensure_ascii=False)
    print('SECILEN', best, score(res[best]))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 4)
