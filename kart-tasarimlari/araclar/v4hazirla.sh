#!/bin/bash
# v4hazirla.sh KAYNAK_KLASOR HEDEF : bakırı profesyonelleştir (tek tip genişlik, itme, ped, damla)
set -e
A=$(dirname $(readlink -f $0)); S=$1; D=$2
rm -rf $D; mkdir -p $D
cp -r $S/amfi_yeni.kicad_pcb $S/amfi_yeni.kicad_pro $S/amfi_yeni.kicad_sch $S/amfi_yeni.kicad_dru $S/amfi_yeni.pretty $S/fp-lib-table $S/sym-lib-table $D/
cp $S/netlist.net $D/ 2>/dev/null || true
q() { grep -v -i "warn\|debug\|swig" || true; }
python3 $A/islem.py genislet2 $D 2>&1 | q | cut -c1-200
IT_TUR=6 IT_R=6 python3 $A/islem.py itele $D 2>&1 | q
python3 $A/islem.py genislet2 $D 2>&1 | q | cut -c1-200
python3 $A/islem.py kaplama $D 2>&1 | q | tail -1
python3 $A/pedbuyut.py $D 2>&1 | q | tail -1
python3 $A/islem.py kaplama $D 2>&1 | q | tail -1
cp $D/amfi_yeni.kicad_pcb $D/damlasiz.kicad_pcb
python3 $A/damla.py $D 2>&1 | q
python3 $A/islem.py istatistik $D 2>&1 | q | cut -c1-300
python3 -c "import sys; sys.path.insert(0,'$A'); import hepsi; print(hepsi.drc('$D'))" 2>&1 | q
