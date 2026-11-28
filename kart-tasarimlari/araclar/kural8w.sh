#!/bin/bash
# kural8v.sh : uzun kart (185x96), g202u'dan yerel tavlama (küçük yarıçap) + yönlendirme
A=$(dirname $(readlink -f $0)); R=$A/../deney/k8w; mkdir -p $R
is() { d=$R/$1; mkdir -p $d
  export FR_SEED=$2 NO_GND=1 EXTRA_STUBS="C23:2:-6:0" NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 T0=3 K_SIG=2 K_CROSS=20 W_GND=0.35 W_INCE=2.0
  python3 $A/kur.py $d $A/../deney/g202r_yer.json > $d/is.log 2>&1
  python3 $A/yerles.py $d/amfi_yeni_bos.kicad_pcb $A/../deney/g202r_yer.json $d/yer.json 100000 $2 $3 >> $d/is.log 2>&1
  python3 $A/hepsi.py $d $d/yer.json 30,40 100 2 >> $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is w1 21 6 & is w2 22 6 & is w3 23 10 & wait
is w4 24 10 & is w5 25 6 & is w6 26 10 & wait
echo BITTI >> $R/ozet.tsv
