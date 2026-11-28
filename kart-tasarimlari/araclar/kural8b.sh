#!/bin/bash
# kural8b.sh : k8 bitince; GND'yi Freerouting'e ver (NO_GND=0) ve/veya üst yüz maliyetini artır
A=$(dirname $(readlink -f $0)); R=$A/../deney/k8b; mkdir -p $R
until grep -q BITTI $A/../deney/k8/ozet.tsv 2>/dev/null; do sleep 30; done
is() { # ad seed nognd costs
  d=$R/$1; mkdir -p $d
  FR_SEED=$2 NO_GND=$3 EXTRA_STUBS="C23:2:-6:0" NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 \
    python3 $A/hepsi.py $d $A/../deney/g202_yer.json $4 100 2 > $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is g1 1 0 40,80 & is g3 3 0 40,80 & is h1 1 1 80,150 & wait
is g5 5 0 40,80 & is h3 3 1 80,150 & is g2 2 0 60,120 & wait
echo BITTI >> $R/ozet.tsv
