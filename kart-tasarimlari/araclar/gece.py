#!/usr/bin/env python3
"""Gece toplu deneme: yeni yerleşim (ön panel sabit) -> yönlendirme -> bitirme -> puan.
gece.py BASLANGIC_NO ADET [PARALEL]   ; tabanlar: deney/gece/tabanlar/*.json (yoksa v3)
Her iş: deney/gece/gNNN ; özet: deney/gece/ozet.tsv (tek satır / iş)
"""
import glob, json, os, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
A = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(A), 'deney', 'gece')
PY = sys.executable


def run(cmd, env, log):
    with open(log, 'a') as f:
        f.write('$ ' + ' '.join(cmd) + '\n'); f.flush()
        return subprocess.run(cmd, env=env, stdout=f, stderr=subprocess.STDOUT).returncode


def puan(r):
    thin = sum(v for k, v in r['genislik_dagilimi_yuzde'].items() if float(k) < 2.0)
    return r['baglantisiz'] * 200 + (r['ihlal'] + r['esleme']) * 100 + r.get('tel_toplam_mm', 0) + 3 * r['gecis_deligi'] + 2 * thin


def job(n):
    rnd = random.Random(n * 7919)
    tabanlar = sorted(glob.glob(os.path.join(R, 'tabanlar', '*.json'))) or [os.path.join(os.path.dirname(A), 'deney', 'v3_yerlesim.json')]
    base = rnd.choice(tabanlar)
    p = dict(seed=n, iters=100000, rad=rnd.choice([8, 12, 16]), k_sig=rnd.choice([1, 2, 3]), t0=rnd.choice([3, 5]),
             k_cross=rnd.choice([10, 20]), w_gnd=0.35, w_ince=rnd.choice([2.0, 1.8]),
             neck=1500, cu_w=2.0, base=os.path.basename(base))
    d = os.path.join(R, f'g{n:03d}')
    os.makedirs(d, exist_ok=True)
    log = os.path.join(d, 'is.log')
    if os.environ.get('GUC_MODU') == '1':
        p.update(movable=os.environ['MOVABLE'][:30] + '..', rad=rnd.choice([int(x) for x in os.environ.get('RAD_LIST', '10,20,30').split(',')]), t0=rnd.choice([2, 4]))
    env = dict(os.environ, K_SIG=str(p['k_sig']), K_CROSS=str(p['k_cross']), W_GND=str(p['w_gnd']),
               W_INCE=str(p['w_ince']), CU_W=str(p['cu_w']), TOP='1', T0=str(p['t0']), NECK_UM=str(p['neck']))
    t0 = time.time()
    run([PY, os.path.join(A, 'kur.py'), d, base], env, log)
    run([PY, os.path.join(A, 'yerles.py'), os.path.join(d, 'amfi_yeni_bos.kicad_pcb'), base, os.path.join(d, 'yer.json'),
         str(p['iters']), str(n), str(p['rad'])], env, log)
    run([PY, os.path.join(A, 'hepsi.py'), d, os.path.join(d, 'yer.json'), '30,40', '100', '2'], env, log)
    out = dict(p, sure_dk=round((time.time() - t0) / 60, 1))
    try:
        s = json.load(open(os.path.join(d, 'secim.json')))
        r = s['sonuclar'][s['secilen_cost']]
        thin = sum(v for k, v in r['genislik_dagilimi_yuzde'].items() if float(k) < 2.0)
        out.update(puan=round(puan(r), 1), baglantisiz=r['baglantisiz'], ihlal=r['ihlal'] + r['esleme'],
                   tel_mm=r.get('tel_toplam_mm'), tel=r.get('ust_tel_parcasi'), via=r['gecis_deligi'],
                   ince_yuzde=round(thin, 1), cost=s['secilen_cost'])
    except Exception as e:
        out.update(puan=9999, hata=str(e)[:80])
    with open(os.path.join(R, 'ozet.tsv'), 'a') as f:
        f.write(f'g{n:03d}\t' + json.dumps(out, ensure_ascii=False) + '\n')
    return out


if __name__ == '__main__':
    os.makedirs(R, exist_ok=True)
    s, k = int(sys.argv[1]), int(sys.argv[2])
    par = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    with ThreadPoolExecutor(par) as ex:
        list(ex.map(job, range(s, s + k)))
