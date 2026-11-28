#!/bin/bash
# kural17.sh : 185x96 denemelerini (bag<=5) bitir + acik.py ile açık uçları kapat; sonuç deney/k17/ozet.tsv
A=$(dirname $(readlink -f $0)); cd $A/../deney; mkdir -p k17; : > k17/ozet.tsv
is_() { s=$1; d=k17/$(echo $s | tr / _)
  rm -rf $d; cp -r $s $d
  bash $A/son_islem.sh $d > $d/son.log 2>&1
  python3 $A/incelt.py $d >> $d/son.log 2>&1
  ACIK_DENEME=60 python3 $A/acik.py $d 2>&1 | grep -vi "swig\|debug" >> $d/son.log
  r=$(python3 -c "import sys; sys.path.insert(0,'$A'); import acik; r=acik.drc('$d/amfi_yeni.kicad_pcb'); print(r[0],r[1],r[2])" 2>/dev/null | tail -1)
  t=$(python3 $A/telkural.py $d 2>/dev/null | tail -1)
  echo -e "$d\t$r\t$t" >> k17/ozet.tsv; }
L=""
for k in k16 k15; do   # yalnız 185x96 turları
  while IFS=$'\t' read -r n s b bag rest; do
    [ "$b" = bag ] && [ "$bag" -le 5 ] && [ -f $k/$n/amfi_yeni.kicad_pcb ] && L="$L $k/$n"
  done < $k/ozet.tsv
done
echo "liste:$L" > k17/liste.txt
N=0
for s in $L; do is_ $s & N=$((N+1)); if [ $N -ge 4 ]; then wait -n; N=$((N-1)); fi; done
wait; echo BITTI >> k17/ozet.tsv
