#!/bin/bash
# kural12.sh : 185x96 (g202r) yerel tavlama + v8 teknikleri
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k12; mkdir -p $R
is() { d=$R/$1; mkdir -p $d
  export FR_SEED=$2 NO_GND=1 EXTRA_STUBS="C23:2:-6:0;RV3:1:-4:-6" KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 \
         NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 T0=3 K_SIG=2 K_CROSS=20 W_GND=0.35 W_INCE=2.0
  python3 $A/kur.py $d $D/g202r_yer.json > $d/is.log 2>&1
  python3 $A/yerles.py $d/amfi_yeni_bos.kicad_pcb $D/g202r_yer.json $d/yer.json 100000 $2 $3 >> $d/is.log 2>&1
  python3 $A/hepsi.py $d $d/yer.json 30,40 100 2 >> $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is m1 101 6 & is m2 102 6 & is m3 103 10 & is m4 104 10 & wait
is m5 105 4 & is m6 106 4 & is m7 107 8 & is m8 108 8 & wait
echo BITTI >> $R/ozet.tsv
