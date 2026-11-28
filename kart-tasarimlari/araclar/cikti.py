#!/usr/bin/env python3
"""Ev baskısı çıktıları: cikti.py KLASOR
ev-baskisi/
  01-alt-bakir-LAZER-negatif-aynali.pdf/.svg/.png  lazer: boyanın yanacağı yer (bakırsız alan) siyah, aynalı
  02-alt-bakir-pozitif-aynali.pdf                     kontrol / toner (bakır siyah, aynalı = bakır yüzden bakış)
  03-alt-bakir-pozitif-ustten.pdf                     parça yüzünden bakış (aynasız)
  04-ustten-yerlesim.pdf                              parça yerleşimi + teller
  05-delik-haritasi.pdf, amfi_yeni.drl                delikler
  06-teller-ustten.pdf                                atlama telleri
  yerlesim.csv                                        parça konumları
Hepsi A4, 1:1. 50 mm cetvel User.Comments katmanında.
"""
import os, subprocess, sys, glob, shutil
import pcbnew

NAME = 'amfi_yeni'


def ruler(d):
    p = os.path.join(d, NAME + '.kicad_pcb')
    b = pcbnew.LoadBoard(p)
    # kenar kutusu (GetBoardEdgesBoundingBox bazı SWIG durumlarında sarmalanmıyor)
    xs, ys = [], []
    for g in b.GetDrawings():
        if g.GetLayer() == pcbnew.Edge_Cuts:
            for q in (g.GetStart(), g.GetEnd()):
                xs.append(q.x); ys.append(q.y)
    x0 = min(xs); y0 = max(ys) + pcbnew.FromMM(6)
    for g in [g for g in b.GetDrawings() if g.GetLayer() == pcbnew.Cmts_User]:
        b.Remove(g)
    M = pcbnew.FromMM

    def line(x1, y1, x2, y2):
        s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pcbnew.VECTOR2I(x1, y1)); s.SetEnd(pcbnew.VECTOR2I(x2, y2))
        s.SetLayer(pcbnew.Cmts_User); s.SetWidth(M(0.3)); b.Add(s)
    line(x0, y0, x0 + M(50), y0)
    for i in range(0, 51, 10):
        line(x0 + M(i), y0, x0 + M(i), y0 - M(3 if i % 50 == 0 else 2))
    t = pcbnew.PCB_TEXT(b); t.SetText('50 mm - kumpasla olc'); t.SetLayer(pcbnew.Cmts_User)
    t.SetPosition(pcbnew.VECTOR2I(x0 + M(75), y0 - M(1))); t.SetTextSize(pcbnew.VECTOR2I(M(2), M(2)))
    b.Add(t)
    b.Save(p)


def run(*a):
    r = subprocess.run(list(a), capture_output=True, text=True)
    if r.returncode != 0:
        print('HATA', ' '.join(a), r.stderr[-500:])


def main(d):
    ruler(d)
    pcb = os.path.join(d, NAME + '.kicad_pcb')
    o = os.path.join(d, 'ev-baskisi')
    if os.path.isdir(o):
        shutil.rmtree(o)
    os.makedirs(o)
    common = ['--black-and-white', '--drill-shape-opt', '1', '--mode-single']
    run('kicad-cli', 'pcb', 'export', 'pdf', '-l', 'B.Cu,Edge.Cuts,User.Comments', '-m', '-n', *common,
        '-o', os.path.join(o, '01-alt-bakir-LAZER-negatif-aynali.pdf'), pcb)
    run('kicad-cli', 'pcb', 'export', 'svg', '-l', 'B.Cu,Edge.Cuts,User.Comments', '-m', '-n', '--exclude-drawing-sheet',
        '--black-and-white', '--drill-shape-opt', '1', '--mode-single',
        '-o', os.path.join(o, '01-alt-bakir-LAZER-negatif-aynali.svg'), pcb)
    run('rsvg-convert', '--dpi-x', '1000', '--dpi-y', '1000', '-b', 'white',
        '-o', os.path.join(o, '01-alt-bakir-LAZER-negatif-aynali_1000dpi.png'),
        os.path.join(o, '01-alt-bakir-LAZER-negatif-aynali.svg'))
    run('kicad-cli', 'pcb', 'export', 'pdf', '-l', 'B.Cu,Edge.Cuts,User.Comments', '-m', *common,
        '-o', os.path.join(o, '02-alt-bakir-pozitif-aynali.pdf'), pcb)
    run('kicad-cli', 'pcb', 'export', 'pdf', '-l', 'B.Cu,Edge.Cuts,User.Comments', *common,
        '-o', os.path.join(o, '03-alt-bakir-pozitif-ustten.pdf'), pcb)
    run('kicad-cli', 'pcb', 'export', 'pdf', '-l', 'F.Fab,F.Silkscreen,F.Cu,Edge.Cuts,User.Comments',
        '--drill-shape-opt', '2', '--mode-single', '--sp',
        '-o', os.path.join(o, '04-ustten-yerlesim.pdf'), pcb)
    run('kicad-cli', 'pcb', 'export', 'pdf', '-l', 'F.Cu,Edge.Cuts,F.Courtyard,User.Comments,User.Eco1',
        '--drill-shape-opt', '2', '--mode-single',
        '-o', os.path.join(o, '06-teller-ustten.pdf'), pcb)
    run('kicad-cli', 'pcb', 'export', 'drill', '--format', 'excellon', '--excellon-units', 'mm',
        '--generate-map', '--map-format', 'pdf', '-o', o + '/', pcb)
    for f in sorted(set(glob.glob(os.path.join(o, '*-drl_map.pdf')) + glob.glob(os.path.join(o, '*_map.pdf')))):
        os.replace(f, os.path.join(o, '05-delik-haritasi.pdf'))
    run('kicad-cli', 'pcb', 'export', 'pos', '--format', 'csv', '--units', 'mm', '--side', 'both',
        '-o', os.path.join(o, 'yerlesim.csv'), pcb)
    # önizleme görselleri
    run('kicad-cli', 'pcb', 'export', 'svg', '-l', 'B.Cu,F.Cu,Edge.Cuts,F.Silkscreen', '--exclude-drawing-sheet',
        '--fit-page-to-board', '--mode-single', '--drill-shape-opt', '2', '-o', os.path.join(d, 'onizleme.svg'), pcb)
    run('rsvg-convert', '--dpi-x', '200', '--dpi-y', '200', '-b', 'white', '-o', os.path.join(d, 'onizleme.png'),
        os.path.join(d, 'onizleme.svg'))
    print('\n'.join(sorted(os.listdir(o))))


if __name__ == '__main__':
    main(sys.argv[1])
