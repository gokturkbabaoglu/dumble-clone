#!/bin/bash
# Lehim haritası: yap.sh KART.kicad_pcb cikti.html
set -e
D="$(cd "$(dirname "$0")" && pwd)"
python3 "$D/cikar.py" "$1" "$D/.veri.json"
python3 - "$D/sablon.html" "$D/.veri.json" "$2" <<'PY'
import sys
t=open(sys.argv[1]).read();d=open(sys.argv[2]).read()
open(sys.argv[3],'w').write(t.replace('/*DATA*/null',d.replace('</','<\\/')))
PY
echo "yazıldı: $2"
