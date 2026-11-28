#!/bin/bash
# kural13.sh : 185x116 (v8 yerleşimi) güç katı yeniden yerleşim; güç GND pedleri YALNIZ alt yüz bakırla
A=$(dirname $(readlink -f $0)); D=$A/../deney; R=$D/k13; mkdir -p $R
is() { d=$R/$1; mkdir -p $d
  export FR_SEED=$2 NO_GND=1 EXTRA_STUBS="C23:2:-6:0;RV3:1:-4:-6" KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 \
         NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 T0=$4 K_SIG=2 K_CROSS=20 W_GND=0.35 W_INCE=2.0 \
         GUC_GND="TB1.2,TB2.2,C7.2,U2.3,C2.2,C24.2" W_GUC=4 \
         MOVABLE="C1,C19,C2,C20,C22,C23,C24,C25,C6,C7,D1,F1,P4,P5,R17,R21,R22,R24,R25,R26,R27,R28,R29,R3,R31,TB1,TB2"
  python3 $A/kur.py $d $D/v8c/yer.json > $d/is.log 2>&1
  python3 $A/yerles.py $d/amfi_yeni_bos.kicad_pcb $D/v8c/yer.json $d/yer.json 60000 $2 $3 >> $d/is.log 2>&1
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
is n1 201 12 8 & is n2 202 16 8 & is n3 203 12 15 & is n4 204 20 15 & wait
is n5 205 10 5 & is n6 206 16 5 & is n7 207 24 10 & is n8 208 12 10 & wait
echo BITTI >> $R/ozet.tsv
