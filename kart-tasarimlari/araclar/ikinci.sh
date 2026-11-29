#!/bin/bash
# ikinci.sh KLASOR : bitmiş kartta eksik bağlantılar için ikinci Freerouting geçişi (mevcut izler sabit, yalnız alt yüz)
A=$(dirname $(readlink -f $0)); d=$1
export SABIT=1 IKINCI=1 TOP=${TOP:-0} NO_GND=1 NECK_UM=2500 NECKDOWN=true KANAL=
cp $d/amfi_yeni.kicad_pcb $d/ikinci_once.kicad_pcb
[ "$SADECE_AL" = 1 ] || python3 $A/yonlendir.py export $d 2>&1 | grep -i "dsn:"
[ "$SADECE_AL" = 1 ] || python3 $A/yonlendir.py run $d ${COSTS:-10,20} ${GECIS:-60} 2 2>&1 | grep bitti
for c in $(echo ${COSTS:-10,20} | tr , " "); do
  s=$d/route/c$(python3 -c "print(float('$c'))").ses; [ -f $s ] || continue
  python3 - $d $s <<'PY' 2>&1 | grep -vi "swig\|debug"
import sys, pcbnew, shutil
d, s = sys.argv[1], sys.argv[2]
b = pcbnew.LoadBoard(d + '/ikinci_once.kicad_pcb')
ok = pcbnew.ImportSpecctraSES(b, s)
for t in b.GetTracks(): t.SetLocked(False)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(s[:-4] + '_ik.kicad_pcb'); print('import', ok, s)
PY
done
