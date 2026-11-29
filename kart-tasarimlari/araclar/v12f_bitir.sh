#!/bin/bash
# v12f_bitir.sh KAYNAK HEDEF : yönlendirilmiş adayı bitirir (kaplama, açık uçlar, güç GND telleri, sabit genişlik, denetim)
A=$(dirname $(readlink -f $0)); S=$1; d=$2
export SABIT=1
q() { grep -v -i "warn\|debug\|swig" || true; }
rm -rf $d; cp -r $S $d
bash $A/son_islem.sh $d > $d/son.log 2>&1
ACIK_DENEME=${ACIK_DENEME:-60} python3 $A/acik.py $d 2>&1 | q >> $d/son.log
# geniş bakır / bakır+tel araması, sonra kaplama bölünmesine karşı ikinci tamamla
CU_FLOOD=60 TAMAMLA_SN=600 CU_MAXD=150 CU_MAXL=200 CU_PAD=30 CU_STEPS=2000000 python3 $A/islem.py tamamla $d 2>&1 | q | grep tamamla: >> $d/son.log
python3 $A/islem.py kaplama $d 2>&1 | q >> $d/son.log
TAMAMLA_SN=300 python3 $A/islem.py tamamla $d 2>&1 | q | grep tamamla: >> $d/son.log
python3 $A/guctel.py $d 2>&1 | q >> $d/son.log
python3 $A/islem.py sabitle $d 2>&1 | q >> $d/son.log
python3 $A/islem.py kaplama $d 2>&1 | q >> $d/son.log
python3 $A/telped.py $d 2>&1 | q | tail -1 >> $d/son.log
python3 $A/islem.py istatistik $d 2>&1 | q > /dev/null
r=$(python3 -c "import sys; sys.path.insert(0,'$A'); import hepsi; r=hepsi.drc('$d'); print(r['ihlal'], r['baglantisiz'], r['esleme'], r['turler'])" 2>/dev/null | tail -1)
t=$(python3 $A/telkural.py $d 2>/dev/null | tail -1)
z=$(python3 -c "import json; s=json.load(open('$d/istatistik.json')); print('dar',s['dar_iz'],'tel',s['ust_tel_parcasi'],s['tel_toplam_mm'],'kart',s['kart_mm'])")
echo -e "$d\tihlal/bag/esleme $r\t$z\t$t"
