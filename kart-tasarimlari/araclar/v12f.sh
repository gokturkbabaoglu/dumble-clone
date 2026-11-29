#!/bin/bash
# v12f.sh TUR "AD SEED ALFA BOSLUK" ... : v12-final denemeleri (sikistir -> kur -> hepsi), 3 paralel
# sonuç deney/v12f/TUR/ozet.tsv
A=$(dirname $(readlink -f $0)); D=$A/../deney/v12f; T=$1; shift; R=$D/$T; mkdir -p $R
export SABIT=1 NO_GND=1 KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 NECK_UM=${NECK_UM:-2500} NECKDOWN=${NECKDOWN:-true} TOP=1 TAMAMLA_SN=200
is() { n=$1; s=$2; al=$3; g=$4; d=$R/$n; rm -rf $d; mkdir -p $d
  python3 $A/sikistir.py ${KAYNAK:-$A/../v12/amfi_yeni.kicad_pcb} $d/yer.json $al $g > $d/is.log 2>&1
  FR_SEED=$s EXTRA_STUBS="C23:2:-6:0;RV3:1:-4:-6" python3 $A/hepsi.py $d $d/yer.json ${COSTS:-30,40} ${GECIS:-100} 2 >> $d/is.log 2>&1
  python3 - $d $n >> $R/ozet.tsv <<'PY'
import json,sys
try:
  s=json.load(open(sys.argv[1]+'/secim.json')); r=s['sonuclar'][s['secilen_cost']]
  print(sys.argv[2], s['secilen_cost'], r['kart_mm'][1], 'bag',r['baglantisiz'],'telihlal',r.get('tel_ihlal'),'drc',r['ihlal'],'dar',r.get('dar_iz'),'tel',r.get('ust_tel_parcasi'),r.get('tel_toplam_mm'),'via',r['gecis_deligi'], sep='\t')
except Exception as e: print(sys.argv[2],'HATA',e,sep='\t')
PY
}
N=0
for job in "$@"; do is $job & N=$((N+1)); if [ $N -ge ${PAR:-3} ]; then wait -n; N=$((N-1)); fi; done
wait; echo BITTI >> $R/ozet.tsv
