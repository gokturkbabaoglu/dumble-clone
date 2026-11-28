#!/bin/bash
# kural12.sh : 185x96 genis tohum taramasi (DRU duzeltilmis)
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k16; mkdir -p $R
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
is r1 501 6 & is r2 502 10 & is r3 503 4 & is r4 504 8 & wait
is r5 505 6 & is r6 506 10 & is r7 507 4 & is r8 508 8 & wait
is r9 509 6 & is r10 510 10 & is r11 511 4 & is r12 512 8 & wait
is r13 513 6 & is r14 514 10 & is r15 515 4 & is r16 516 8 & wait
is r17 517 6 & is r18 518 10 & is r19 519 4 & is r20 520 8 & wait
is r21 521 6 & is r22 522 10 & is r23 523 4 & is r24 524 8 & wait
echo BITTI >> $R/ozet.tsv
