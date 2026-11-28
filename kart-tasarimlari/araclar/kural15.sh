#!/bin/bash
# kural12.sh : 185x96 genis tohum taramasi (DRU duzeltilmis)
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k15; mkdir -p $R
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
is q1 401 6 & is q2 402 6 & is q3 403 10 & is q4 404 10 & wait
is q5 405 4 & is q6 406 4 & is q7 407 8 & is q8 408 8 & wait
is q9 409 6 & is q10 410 10 & is q11 411 4 & is q12 412 8 & wait
is q13 413 6 & is q14 414 10 & is q15 415 4 & is q16 416 8 & wait
echo BITTI >> $R/ozet.tsv
