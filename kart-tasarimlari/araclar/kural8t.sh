#!/bin/bash
# kural8t.sh : Freerouting yalnız alt yüz (TOP=0), kalan bağlantılar tamamla ile kurala uygun düz tel
A=$(dirname $(readlink -f $0)); R=$A/../deney/k8t; mkdir -p $R
is() { d=$R/$1; mkdir -p $d
  FR_SEED=$2 NO_GND=$3 EXTRA_STUBS="C23:2:-6:0" NECK_UM=1500 TOP=0 CU_W=2.0 TAMAMLA_SN=300 \
    python3 $A/hepsi.py $d $A/../deney/g202r_yer.json 30 100 2 > $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is t2 2 1 & is t3 3 1 & is t5 5 1 & wait
echo BITTI >> $R/ozet.tsv
