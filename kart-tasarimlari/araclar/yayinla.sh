#!/bin/bash
# yayinla.sh KAYNAK_KLASOR SURUM "not" [ONCEKI_RAPOR.md]
# Seçilen deneyi kart-tasarimlari/SURUM/ klasörüne temiz kopyalar, çıktıları/README/inceleme paketini üretir.
set -e
A=$(dirname "$(readlink -f "$0")"); K=$(dirname "$A")
SRC=$1; V=$2; NOTE=$3; PREV=$4
D=$K/$V
rm -rf "$D"; mkdir -p "$D"
for f in amfi_yeni.kicad_pcb amfi_yeni.kicad_pro amfi_yeni.kicad_sch amfi_yeni.kicad_dru fp-lib-table sym-lib-table netlist.net secim.json guctel.json; do
  [ -e "$SRC/$f" ] && cp "$SRC/$f" "$D/"
done
cp -r "$SRC/amfi_yeni.pretty" "$D/"
# lib_footprint_mismatch: tel ucu ortak delik için ped deliği bilerek büyütüldü
python3 - "$D/amfi_yeni.kicad_pro" <<'PY'
import json,sys
p=sys.argv[1]; j=json.load(open(p))
j['board']['design_settings'].setdefault('rule_severities',{})['lib_footprint_mismatch']='ignore'
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
PY
python3 "$A/islem.py" istatistik "$D" >/dev/null 2>&1
kicad-cli pcb drc --schematic-parity --format json --severity-error --severity-warning -o "$D/drc.json" "$D/amfi_yeni.kicad_pcb" >/dev/null 2>&1
python3 "$A/etiket.py" "$D" 2>&1 | grep -v -i swig
python3 "$A/telno.py" "$D" 2>&1 | grep -v -i "swig\|warn\|debug"
python3 "$A/cikti.py" "$D" 2>&1 | grep -v -i "warn\|swig" | tail -2
kicad-cli pcb drc --schematic-parity --format json --severity-error --severity-warning -o "$D/drc.json" "$D/amfi_yeni.kicad_pcb" >/dev/null 2>&1
# secim.json: ham yönlendirme sonuçlarının yanına son kartın gerçek durumu
python3 - "$D" <<'PY'
import json,sys,os
d=sys.argv[1]; p=os.path.join(d,'secim.json')
if os.path.exists(p):
    s=json.load(open(p)); r=json.load(open(os.path.join(d,'drc.json')))
    s['not']='sonuclar = ham Freerouting denemeleri (tamamlama/tel öncesi); son kartın durumu son_kart altında'
    s['son_kart']={'baglantisiz':len(r['unconnected_items']),'drc_ihlal':len([x for x in r['violations'] if not x['type'].startswith('silk') and x['type']!='lib_footprint_mismatch']),'sema_esligi':len(r['schematic_parity'])}
    json.dump(s,open(p,'w'),indent=1,ensure_ascii=False)
PY
python3 "$A/rapor.py" "$D" "$NOTE"
python3 "$A/inceleme.py" paket "$D" $PREV 2>&1 | grep -v -i "warn\|swig" | tail -1
python3 - "$D/drc.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1])); v=[x for x in d['violations'] if not x['type'].startswith('silk')]
print('DRC ihlal',len(v),'baglantisiz',len(d['unconnected_items']),'esleme',len(d['schematic_parity']))
PY
# kaplama–kenar boşluğu (DRC'nin kaçırdığı durum için ayrı kontrol)
python3 - "$D/amfi_yeni.kicad_pcb" <<'PY' 2>&1 | grep -v -i "warn\|swig\|debug"
import sys, pcbnew
b = pcbnew.LoadBoard(sys.argv[1]); e = b.GetBoardEdgesBoundingBox()
m = 99
for z in b.Zones():
    if z.GetIsRuleArea():
        continue
    fb = z.GetFilledPolysList(pcbnew.B_Cu).BBox()
    m = min(m, pcbnew.ToMM(fb.GetLeft() - e.GetLeft()), pcbnew.ToMM(e.GetRight() - fb.GetRight()),
            pcbnew.ToMM(fb.GetTop() - e.GetTop()), pcbnew.ToMM(e.GetBottom() - fb.GetBottom()))
print(f'kaplama-kenar en az {m:.2f} mm', 'TAMAM' if m >= 0.99 else 'HATA')
PY
python3 "$A/telkural.py" "$D" 2>&1 | grep -v -i swig | tail -1
