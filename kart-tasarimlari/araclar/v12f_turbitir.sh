#!/bin/bash
# v12f_turbitir.sh TUR [aday...] : turdaki adayları güncel araçlarla yeniden bitirir (yönlendirme aynı) -> TUR/bitir.tsv
A=$(dirname $(readlink -f $0)); R=$A/../deney/v12f/$1; shift
export SABIT=1 NO_GND=1 KANAL="J2.R-J2.T" CU_MAXD=120 CU_PAD=20 CU_STEPS=600000 CU_MAXL=160 TAMAMLA_SN=300
cd $R
L="$@"; [ -z "$L" ] && L=$(ls -d */ | grep -v son_ | tr -d /)
f() { python3 $A/hepsi.py $1 - 30,40 0 > $1/yeniden.log 2>&1; bash $A/v12f_bitir.sh $1 son_$1 >> bitir.tsv 2>&1; }
N=0
for d in $L; do f $d & N=$((N+1)); if [ $N -ge ${PAR:-3} ]; then wait -n; N=$((N-1)); fi; done
wait; echo BITTI >> bitir.tsv
