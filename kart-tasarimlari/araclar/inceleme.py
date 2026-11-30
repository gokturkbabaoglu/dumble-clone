#!/usr/bin/env python3
"""Bağımsız inceleme paketi + claude -p ile salt okunur inceleme.

  inceleme.py paket KLASOR [ONCEKI_RAPOR.md]   -> KLASOR/inceleme/
  inceleme.py calistir KLASOR                  -> KLASOR/inceleme/RAPOR.md  (claude -p, yalnız Read/Grep/Glob)
"""
import json, os, shutil, subprocess, sys

NAME = 'amfi_yeni'
A = os.path.dirname(os.path.abspath(__file__))


def paket(d, prev=None):
    import pcbnew
    o = os.path.join(d, 'inceleme')
    if os.path.isdir(o):
        shutil.rmtree(o)
    os.makedirs(o)
    TM = pcbnew.ToMM
    b = pcbnew.LoadBoard(os.path.join(d, NAME + '.kicad_pcb'))
    # ped tablosu
    with open(os.path.join(o, 'pedler.tsv'), 'w') as f:
        f.write('ref\tdeger\tayakizi\tped\tag\tx_mm\ty_mm\tdelik_mm\tped_mm\tsekil\n')
        for fp in sorted(b.GetFootprints(), key=lambda x: x.GetReference()):
            for p in sorted(fp.Pads(), key=lambda x: x.GetNumber()):
                s = p.GetSize(pcbnew.B_Cu)
                f.write(f'{fp.GetReference()}\t{fp.GetValue()}\t{fp.GetFPID().GetLibItemName()}\t{p.GetNumber()}\t'
                        f'{p.GetNetname()}\t{TM(p.GetPosition().x):.2f}\t{TM(p.GetPosition().y):.2f}\t'
                        f'{TM(p.GetDrillSize().x):.2f}\t{TM(s.x):.2f}x{TM(s.y):.2f}\t{p.ShowPadShape(pcbnew.B_Cu)}\n')
    # ağ bazında iz genişlikleri
    nets = {}
    for t in b.GetTracks():
        if t.Type() != pcbnew.PCB_TRACE_T:
            continue
        k = (t.GetNetname(), 'B.Cu' if t.GetLayer() == pcbnew.B_Cu else 'F.Cu(tel)')
        e = nets.setdefault(k, {'min': 99, 'max': 0, 'uzunluk': 0})
        w = TM(t.GetWidth())
        e['min'] = min(e['min'], w); e['max'] = max(e['max'], w); e['uzunluk'] += TM(t.GetLength())
    with open(os.path.join(o, 'ag_iz_genislikleri.tsv'), 'w') as f:
        f.write('ag\tkatman\ten_ince_mm\ten_kalin_mm\tuzunluk_mm\n')
        for (n, l), e in sorted(nets.items()):
            f.write(f'{n}\t{l}\t{e["min"]:.2f}\t{e["max"]:.2f}\t{e["uzunluk"]:.1f}\n')
    # kopyalar
    for fn in ('netlist.net', 'drc.json', 'istatistik.json', 'secim.json', 'README.md', 'onizleme.png',
               NAME + '.kicad_sch', NAME + '.kicad_pcb', NAME + '.kicad_dru'):
        if os.path.exists(os.path.join(d, fn)):
            shutil.copy(os.path.join(d, fn), o)
    shutil.copytree(os.path.join(d, NAME + '.pretty'), os.path.join(o, NAME + '.pretty'))
    if os.path.isdir(os.path.join(d, 'ev-baskisi')):
        shutil.copytree(os.path.join(d, 'ev-baskisi'), os.path.join(o, 'ev-baskisi'))
    subprocess.run(['kicad-cli', 'sch', 'export', 'pdf', '-o', os.path.join(o, 'sema.pdf'),
                    os.path.join(d, NAME + '.kicad_sch')], capture_output=True)
    subprocess.run(['kicad-cli', 'sch', 'erc', '--format', 'json', '-o', os.path.join(o, 'erc.json'),
                    os.path.join(d, NAME + '.kicad_sch')], capture_output=True)
    # görseller: alt bakır (üstten bakış) ve yerleşim
    pcb = os.path.join(d, NAME + '.kicad_pcb')
    for nm, layers in (('alt_bakir_ustten', 'B.Cu,Edge.Cuts'), ('yerlesim_ustten', 'F.Fab,F.Cu,Edge.Cuts,F.Courtyard'),
                       ('hepsi_ustten', 'B.Cu,F.Cu,Edge.Cuts,F.Fab')):
        svg = os.path.join(o, nm + '.svg')
        subprocess.run(['kicad-cli', 'pcb', 'export', 'svg', '-l', layers, '--exclude-drawing-sheet', '--fit-page-to-board',
                        '--mode-single', '--drill-shape-opt', '2', '-o', svg, pcb], capture_output=True)
        subprocess.run(['rsvg-convert', '--dpi-x', '150', '--dpi-y', '150', '-b', 'white', '-o',
                        os.path.join(o, nm + '.png'), svg], capture_output=True)
    for p in ('../../../guncel/parca-gorselleri',):
        src = os.path.normpath(os.path.join(d, p))
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(o, 'parca-gorselleri'))
    if prev and os.path.exists(prev):
        shutil.copy(prev, os.path.join(o, 'ONCEKI_RAPOR.md'))
    brif = os.environ.get('BRIF') or ('BRIF_v12f.md' if os.environ.get('SABIT', '0') == '1' else 'BRIF.md')
    shutil.copy(os.path.join(A, brif), os.path.join(o, 'BRIF.md'))
    print('paket:', o)


def calistir(d, model='opus'):
    o = os.path.abspath(os.path.join(d, 'inceleme'))
    prompt = ('Sen bağımsız bir PCB inceleyicisisin. Çalışma klasörün: ' + o + ' . Önce BRIF.md dosyasını oku ve '
              'oradaki talimatlara harfiyen uy. Yalnız bu klasördeki dosyaları oku; hiçbir dosyayı değiştirme. '
              'Raporunu yalnızca son mesajında, Markdown olarak ver.')
    r = subprocess.run(['claude', '-p', '--model', model, '--allowedTools', 'Read,Grep,Glob',
                        '--disallowedTools', 'Bash,Edit,Write,WebFetch,WebSearch,Agent',
                        '--add-dir', o, '--', prompt], cwd=o, capture_output=True, text=True, timeout=3600)
    out = r.stdout.strip()
    open(os.path.join(o, 'RAPOR.md'), 'w').write(out + ('\n\n<!-- stderr: ' + r.stderr[-800:] + ' -->' if r.returncode else ''))
    print('rapor:', os.path.join(o, 'RAPOR.md'), 'kod', r.returncode, 'uzunluk', len(out))
    if r.returncode != 0 or len(out) < 200:
        print('UYARI: inceleme tamamlanamadı (kota olabilir):', (r.stderr or out)[-400:])


if __name__ == '__main__':
    if sys.argv[1] == 'paket':
        paket(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        calistir(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'opus')
