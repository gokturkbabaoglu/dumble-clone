"""incelt.py KLASOR : 0,8 mm boşluğu birkaç mikron kaçıran izleri (DRC 'clearance', actual >= 0,6) gereken kadar inceltir.
İz alt yüzde ve inceltme sonrası >= 1,5 mm kalacaksa yapılır; kaplama yeniden doldurulur, en fazla 4 tur."""
import sys, os, json, subprocess, math, pcbnew

MIN_W, CLR = 1.5, 0.8


def drc(P):
    out = P + '.inc.json'
    subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json', '--severity-error', '--severity-warning', '-o', out, P], capture_output=True)
    d = json.load(open(out)); os.remove(out)
    return [x for x in d['violations'] if x['type'] == 'clearance']


def main(d):
    P = os.path.join(d, 'amfi_yeni.kicad_pcb')
    for tur in range(4):
        v = drc(P)
        if not v:
            print('incelt: clearance ihlali yok'); return 0
        b = pcbnew.LoadBoard(P)
        byid = {t.m_Uuid.AsString(): t for t in b.GetTracks()}
        n = 0
        for x in v:
            import re
            m = re.search(r'actual ([0-9.]+) mm', x['description'])
            if not m:
                continue
            act = float(m.group(1)); need = CLR - act
            if need <= 0 or need > 0.2:
                continue
            for it in x['items']:
                t = byid.get(it.get('uuid'))
                if t is None or t.Type() != pcbnew.PCB_TRACE_T or t.GetLayer() != pcbnew.B_Cu:
                    continue
                w = pcbnew.ToMM(t.GetWidth()); nw = math.floor((w - 2 * need - 0.01) * 100) / 100
                if nw >= MIN_W:
                    t.SetWidth(pcbnew.FromMM(nw)); n += 1
                    print(f'  iz {t.GetNetname()} {w:.2f} -> {nw:.2f} mm (bosluk {act:.4f})')
                    break
        if not n:
            print('incelt: duzeltilemeyen', len(v)); return len(v)
        pcbnew.ZONE_FILLER(b).Fill(b.Zones())
        b.Save(P)
    v = drc(P)
    print('incelt: kalan', len(v))
    return len(v)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
