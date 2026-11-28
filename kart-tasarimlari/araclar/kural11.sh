#!/bin/bash
# kural11.sh : uzun kart v3 yerleşimi + RV3.1 GND saplaması (LED ters, J2 kanalı)
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k11; mkdir -p $R
is() { d=$R/$1; mkdir -p $d; cp $D/k8v/v3/yer.json $d/yer.json
  FR_SEED=$2 NO_GND=1 EXTRA_STUBS="C23:2:-6:0;$3" KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 \
    python3 $A/hepsi.py $d $d/yer.json 30,40 100 2 > $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is u13 13 "RV3:1:0:-8" & is u33 33 "RV3:1:0:-8" & is l13 13 "RV3:1:-4:-6" & is u53 53 "RV3:1:0:-8" & wait
is l33 33 "RV3:1:-4:-6" & is u63 63 "RV3:1:0:-8" & is u73 73 "RV3:1:0:-10" & is l53 53 "RV3:1:-4:-6" & wait
echo BITTI >> $R/ozet.tsv
