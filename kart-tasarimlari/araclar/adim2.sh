#!/bin/bash
# adim2.sh TUR "AD SEED ITER K_SIG" ... : 2. adım (sinyal akışı bölgeleri + parazit cezası) yerleşim -> yönlendirme -> bitirme
A=$(dirname $(readlink -f $0)); D=$A/../deney/adim2; T=$1; shift; R=$D/$T; mkdir -p $R
export SABIT=1 NO_GND=1 KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 NECK_UM=2500 NECKDOWN=true TOP=1 TAMAMLA_SN=200
export KACIS="U2:1:-6:0;U2:2:-6:0;U2:4:2:-2.3" YOL="U2.4>R25.2:2.0:11.6" BOLGE=${BOLGE:-$D/bolge.json}
SABITLER="J1 RV4 RV1 RV2 RV3 J2 D2 MH1 MH2 MH3 MH4 MH5 U2 R25"
is() { n=$1; s=$2; it=$3; ks=$4; d=$R/$n; rm -rf $d; mkdir -p $d
  python3 $A/kur.py $d ${TABAN:-$A/../deney/adim2/v12f_yer.json} > $d/is.log 2>&1
  MOV=$(python3 -c "import json;p=json.load(open('${TABAN:-$A/../deney/adim2/v12f_yer.json}'));print(','.join(r for r in p if not r.startswith('_') and r not in '$SABITLER'.split()))")
  MOVABLE=$MOV T0=${T0:-3} K_SIG=$ks SIG_D=${SIG_D:-10} K_CROSS=${K_CROSS:-20} W_GND=0.35 K_BOLGE=${K_BOLGE:-20} \
    python3 $A/yerles.py $d/amfi_yeni_bos.kicad_pcb ${TABAN:-$A/../deney/adim2/v12f_yer.json} $d/yer.json $it $s ${RAD:-8} >> $d/is.log 2>&1
  python3 -c "import json;t=json.load(open('${TABAN:-$A/../deney/adim2/v12f_yer.json}'));y=json.load(open('$d/yer.json'));y['_kenar']=t['_kenar'];json.dump(y,open('$d/yer.json','w'),indent=0)"
  FR_SEED=$s EXTRA_STUBS="C23:2:-6:0;RV3:1:-4:-6" python3 $A/hepsi.py $d $d/yer.json ${COSTS:-30,40} ${GECIS:-100} 2 >> $d/is.log 2>&1
  bash $A/v12f_bitir.sh $d $R/son_$n >> $R/bitir.tsv 2>&1
}
N=0
for job in "$@"; do is $job & N=$((N+1)); if [ $N -ge ${PAR:-3} ]; then wait -n; N=$((N-1)); fi; done
wait; echo BITTI >> $R/bitir.tsv
