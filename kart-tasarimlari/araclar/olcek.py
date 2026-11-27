#!/usr/bin/env python3
"""olcek.py SY SX TABAN.json CIKTI.json : ön panel sabit, diğer parçalar ölçeklenir."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deney import placement
base = json.load(open(sys.argv[3])) if sys.argv[3] != '-' else {}
json.dump(placement(float(sys.argv[1]), float(sys.argv[2]), base), open(sys.argv[4], 'w'), indent=0)
