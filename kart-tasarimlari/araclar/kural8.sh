#!/bin/bash
# kural8.sh : g202 yerleşimi, yeni kurallar (kaplama 1,5 mm, tel <=25 mm düz), farklı tohum/saplama
A=$(dirname $(readlink -f $0)); R=$A/../deney/k8; mkdir -p $R
is() { # ad seed stub
  d=$R/$1; mkdir -p $d
  FR_SEED=$2 EXTRA_STUBS="$3" NECK_UM=1500 TOP=1 CU_W=2.0 TAMAMLA_SN=200 \
    python3 $A/hepsi.py $d $A/../deney/g202_yer.json 30,40 100 2 > $d/is.log 2>&1
  python3 - $d $1 >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'tel',r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
is s1 1 "C23:2:-6:0" & is s3 3 "C23:2:-6:0" & is s5 5 "C23:2:-6:0" & wait
is s2 2 "C23:2:-6:0" & is s4 4 "" & is s6 6 "" & wait
echo BITTI >> $R/ozet.tsv
