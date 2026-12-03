#!/bin/bash
# son_islem.sh KLASOR : ped uzatma + kaplama + damla + DRC (yönlendirme bitmiş kart için)
A=$(dirname $(readlink -f $0)); D=$1
q() { grep -v -i "warn\|debug\|swig" || true; }
python3 $A/kutuphane.py $A/../v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/amfi_yeni.pretty $D/amfi_yeni.pretty >/dev/null 2>&1
python3 $A/islem.py kaplama $D 2>&1 | q | tail -1
[ "$SABIT" = 1 ] || python3 $A/pedbuyut.py $D 2>&1 | q | tail -1   # v12-final: oval pedler sabit
python3 $A/islem.py kaplama $D 2>&1 | q | tail -1
cp $D/amfi_yeni.kicad_pcb $D/damlasiz.kicad_pcb
[ "$SABIT" = 1 ] || python3 $A/damla.py $D 2>&1 | q   # v12-final: tek genişlik, damla yok
python3 $A/telped.py $D 2>&1 | q | tail -1
python3 $A/islem.py istatistik $D 2>&1 | q | cut -c1-300
python3 -c "import sys; sys.path.insert(0,'$A'); import hepsi; print(hepsi.drc('$D'))" 2>&1 | q
