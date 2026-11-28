#!/bin/bash
# kural13.sh : 185x116 (v8 yerleşimi) güç katı yeniden yerleşim; güç GND pedleri YALNIZ alt yüz bakırla
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k14; mkdir -p $R
is() { d=$R/$1; mkdir -p $d; Y=${5:-$D/v8c/yer.json}
  export FR_SEED=$2 NO_GND=1 EXTRA_STUBS="RV3:1:-4:-6" KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 \
         NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 T0=$4 K_SIG=2 K_CROSS=20 W_GND=0.35 W_INCE=2.0 \
         GUC_GND="TB1.2,TB2.2,C7.2,U2.3,C2.2,C24.2" W_GUC=4 \
         MOVABLE="C1,C19,C2,C20,C22,C23,C24,C25,C6,C7,D1,F1,P4,P5,R17,R21,R22,R24,R25,R26,R27,R28,R29,R3,R31,TB1,TB2"
  python3 $A/kur.py $d $Y > $d/is.log 2>&1
  python3 $A/yerles.py $d/amfi_yeni_bos.kicad_pcb $Y $d/yer.json 60000 $2 $3 >> $d/is.log 2>&1
  python3 $A/hepsi.py $d $d/yer.json 30,40 100 2 >> $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY' 2>/dev/null
import json,sys,os
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])) if False else '/home/gokturk/Projects/dumble-clone/kart-tasarimlari/araclar')
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  import pcbnew, guctel
  b=pcbnew.LoadBoard(sys.argv[1]+'/amfi_yeni.kicad_pcb'); pw,gi=guctel.power_wires(b)
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'],'guctel',len(pw),'gucada',len(gi), sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is p1 301 12 8 & is p2 302 16 8 & is p3 303 12 15 & is p4 304 20 15 & wait
is p5 305 6 3 $D/k13/n2/yer.json & is p6 306 10 3 $D/k13/n2/yer.json & is p7 307 6 6 $D/k13/n2/yer.json & is p8 308 10 6 $D/k13/n2/yer.json & wait
echo BITTI >> $R/ozet.tsv
