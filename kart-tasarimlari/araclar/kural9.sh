#!/bin/bash
# kural9.sh : en iyi yerleşimler + J2.R-J2.T kanalı
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k9; mkdir -p $R
is() { d=$R/$1; mkdir -p $d; cp $D/$3/yer.json $d/yer.json
  FR_SEED=$2 NO_GND=1 EXTRA_STUBS="C23:2:-6:0" KANAL="J2.R-J2.T" NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 \
    python3 $A/hepsi.py $d $d/yer.json 30,40 100 2 > $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is w2 22 k8w/w2 & is w5 25 k8w/w5 & is w3 23 k8w/w3 & is v3 13 k8v/v3 & wait
is v6 16 k8v/v6 & is v5 15 k8v/v5 & is w2b 32 k8w/w2 & is v3b 33 k8v/v3 & wait
echo BITTI >> $R/ozet.tsv
