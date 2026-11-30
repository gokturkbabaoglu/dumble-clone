"""gucteli.py KLASOR : güç ağlarındaki (V12, V2, V3, besleme girişi, hoparlör yolu) atlama tellerini GÜÇ TELİ yapar.
v13 inceleme bulgusu #2: besleme ve hoparlör akımı zil telinden geçmesin.
  - telin uçlarındaki geçiş delikleri Ø3,2 / 1,3 mm olur (≥0,5 mm² yalıtımlı kablo girer),
  - tel üstte 1,6 mm çizilir (telkural JW_GUC ile denetler).
Her tel için ayrı denenir: kaplama yeniden doldurulur, DRC ihlali/bağlantısız artarsa o tel geri alınır.
"""
import sys, os, json, subprocess, pcbnew

GUC = ('/V12', '/V2', '/V3', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)', 'Net-(C25-Pad2)',
       'Net-(TB2-Pin_1)')
TM, FM = pcbnew.ToMM, pcbnew.FromMM
VIA_D, VIA_H, W_TOP = 3.2, 1.3, 1.6
d = sys.argv[1]
P = os.path.join(d, 'amfi_yeni.kicad_pcb')


def drc():
    rep = os.path.join(d, 'drc_gt.json')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '--severity-warning', '-o', rep, P],
                   capture_output=True)
    j = json.load(open(rep))
    v = [x for x in j['violations'] if not x['type'].startswith('silk') and x['type'] != 'lib_footprint_mismatch']
    return len(v), len(j['unconnected_items'])


def fill(b):
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())


def key(v):
    return (round(TM(v.x), 2), round(TM(v.y), 2))


b = pcbnew.LoadBoard(P)
fill(b); b.Save(P)
base = drc()
wires = [(key(t.GetStart()), key(t.GetEnd()), t.GetNetname()) for t in b.GetTracks()
         if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and t.GetNetname() in GUC]
ok, bad = [], []
for (s, e, net) in wires:
    b = pcbnew.LoadBoard(P)
    for t in b.GetTracks():
        if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and {key(t.GetStart()), key(t.GetEnd())} == {s, e}:
            t.SetWidth(FM(W_TOP))
        if t.Type() == pcbnew.PCB_VIA_T and key(t.GetPosition()) in (s, e):
            t.SetWidth(FM(VIA_D)); t.SetDrill(FM(VIA_H))
    fill(b)
    tmp = P + '.gt.kicad_pcb'
    os.replace(P, tmp)
    b.Save(P)
    r = drc()
    if r[0] <= base[0] and r[1] <= base[1]:
        os.remove(tmp); ok.append('%s %s-%s' % (net, s, e))
    else:
        os.replace(tmp, P); bad.append('%s %s-%s %s' % (net, s, e, r))
print('gucteli: guc teli', len(ok), ok)
print('gucteli: sigmadi', len(bad), bad)
