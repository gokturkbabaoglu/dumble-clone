#!/usr/bin/env python3
"""Kartı sıfırdan kurar (yollar yok).

Kullanım: kur.py HEDEF_KLASOR [yerlesim.json]

- Şema (.kicad_sch) ve proje kaynaktan aynen kopyalanır: ŞEMA DEĞİŞMEZ.
- Parça yolları (KIID path), referans, değer, konum eski karttan alınır;
  yerlesim.json {ref: [x, y, aci]} ile konum değiştirilebilir,
  ayrıca {"_kenar": [x0, y0, x1, y1]} kart kenarı.
- Ağlar kicad-cli ile şemadan çıkarılan netlist'ten atanır.
- Net sınıfları, kural dosyası, üst yüzde parça gövdesi yasak bölgeleri.
"""
import json, os, re, shutil, subprocess, sys
import pcbnew

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get('KUR_SRC') or os.path.join(ROOT, 'v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19')
NAME = 'amfi_yeni'
MM = pcbnew.FromMM

# --- Net sınıfları (yönlendirme genişlikleri; genişletme sonra yapılır) ---
# Ince: 2,54 mm aralıklı pinlere (U1 DIP-8, TR1, D2 LED) değen ağlar; pedden 1,5 mm'den kalın iz çıkamaz.
# Guc: besleme ve hoparlör akım yolu.
GUC = ['/V12', 'Net-(D1-A)', 'Net-(P4-Pin_1)', 'Net-(TB1-Pin_1)', 'Net-(C25-Pad1)',
       'Net-(C25-Pad2)', 'Net-(TB2-Pin_1)', 'Net-(J2-PadS)']
if os.environ.get('SABIT', '0') == '1':   # v12-final: V2/V3 de güç (2,5 mm); ince sınıf yok (W_INCE=2,0)
    GUC += ['/V3'] + ([] if os.environ.get('V2_DAR', '0') == '1' else ['/V2'])
    GUC.remove('Net-(J2-PadS)')   # kulaklık dönüşü: 2,0   # V2 2,0 ile yönlenir (U1.6), sabitle 2,5'e çıkarır
    os.environ.setdefault('W_INCE', '2.0')
INCE_REFS = ('U1', 'TR1', 'D2')
W_DEF, W_INCE, W_GUC = (float(os.environ.get(v, d)) for v, d in (('W_DEF', 2.0), ('W_INCE', 1.5), ('W_GUC', 2.5)))
CLR = 0.8
VIA_D, VIA_DR = 2.6, 0.9


def netlist(sch, out):
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadsexpr', '-o', out, sch],
                   check=True, capture_output=True)
    t = open(out, encoding='utf-8').read()
    t = t[t.index('(nets'):]
    pin2net = {}
    for blk in re.split(r'\(net\s*\n', t)[1:]:
        n = re.search(r'\(name "([^"]*)"\)', blk).group(1)
        for r, p in re.findall(r'\(ref "([^"]+)"\)\s*\(pin "([^"]+)"\)', blk):
            pin2net[(r, p)] = n
    return pin2net


def write_project(dst, classes, assign):
    pro = json.load(open(os.path.join(SRC, NAME + '.kicad_pro'), encoding='utf-8'))
    base = pro['net_settings']['classes'][0]
    cl = []
    for name, w in classes:
        c = dict(base)
        c.update(name=name, track_width=w, clearance=0.3, via_diameter=VIA_D, via_drill=VIA_DR)
        if name != 'Default':
            c['priority'] = len(cl)
        cl.append(c)
    pro['net_settings']['classes'] = cl
    pro['net_settings']['netclass_assignments'] = {n: [c] for n, c in assign.items()}
    pro['net_settings']['netclass_patterns'] = [{'netclass': c, 'pattern': n} for n, c in assign.items()]
    r = pro['board']['design_settings']['rules']
    r.update(min_clearance=0.3, min_copper_edge_clearance=0.1, min_track_width=0.5,
             min_via_annular_width=0.35, min_via_diameter=2.0, min_through_hole_diameter=0.7,
             min_hole_clearance=0.5, min_hole_to_hole=0.5, min_resolved_spokes=1)
    ds = pro['board']['design_settings']
    # tel ucu ortak delik: ped deliği bilerek büyütüldü (README'de listeli)
    ds.setdefault('rule_severities', {})['lib_footprint_mismatch'] = 'ignore'
    ds.setdefault('defaults', {})
    ds['track_widths'] = [0.0, 1.0, 1.5, 2.0, 2.5, 3.0]
    ds['via_dimensions'] = [{'diameter': 0.0, 'drill': 0.0}, {'diameter': VIA_D, 'drill': VIA_DR}]
    json.dump(pro, open(os.path.join(dst, NAME + '.kicad_pro'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)


DRU_RN = '0.1' if os.environ.get('SABIT', '0') == '1' else '0.3'   # v12-final: R pedi 2,6 mm (RN boşta, köprü zararsız)
DRU = """(version 1)
(rule "Genel bosluk"
  (constraint clearance (min 0.8mm)))
(rule "Bakir kenar boslugu"
  (constraint edge_clearance (min 1.0mm)))
(rule "En ince iz alt yuz"
  (layer "B.Cu")
  (constraint track_width (min 1.5mm)))
(rule "Atlama teli ust yuz"
  (layer "F.Cu")
  (constraint track_width (min 0.5mm)))
(rule "On panel jak cevresi kenar"
  (condition "A.intersectsCourtyard('J1') || A.intersectsCourtyard('J2')")
  (constraint edge_clearance (min JAKKENARmm)))
(rule "On panel jaklari kenar"
  (condition "A.Parent == 'J1' || A.Parent == 'J2' || B.Parent == 'J1' || B.Parent == 'J2'")
  (constraint edge_clearance (min JAKPEDmm)))
(rule "J2 RN bosta pin"
  (condition "(A.Parent == 'J2' && A.Pad_Number == 'RN' && B.NetName == 'Net-(C25-Pad2)') || (B.Parent == 'J2' && B.Pad_Number == 'RN' && A.NetName == 'Net-(C25-Pad2)')")
  (constraint clearance (min 0.3mm)))
(rule "TDA2003 capraz pedler (kullanici ped olcusu 2,6x3,4)"
  (condition "A.Parent == 'U2' && B.Parent == 'U2'")
  (constraint clearance (min 0.7mm)))
(rule "Halka"
  (constraint annular_width (min 0.35mm)))
"""


def body_bbox(fp):
    """Parça gövdesi: F.Fab çizimlerinin kutusu (yoksa courtyard)."""
    bb = None
    pcs = [p.GetPosition() for p in fp.Pads()]
    near = lambda v: any(abs(v.x - c.x) < MM(0.3) and abs(v.y - c.y) < MM(0.3) for c in pcs)
    for g in fp.GraphicalItems():
        if g.GetLayer() == pcbnew.F_Fab and g.GetClass() != 'PCB_TEXT':
            if g.GetClass() == 'PCB_SHAPE' and g.GetShape() == pcbnew.SHAPE_T_SEGMENT and (near(g.GetStart()) or near(g.GetEnd())):
                continue   # bacak çizgisi, gövde değil
            b = g.GetBoundingBox()
            if bb is None:
                bb = pcbnew.BOX2I(b.GetPosition(), b.GetSize())
            else:
                bb.Merge(b)
    return bb if bb is not None else courtyard_bbox(fp)


def courtyard_bbox(fp):
    bb = None
    for g in fp.GraphicalItems():
        if g.GetLayer() == pcbnew.F_CrtYd:
            b = g.GetBoundingBox()
            if bb is None:
                bb = pcbnew.BOX2I(b.GetPosition(), b.GetSize())
            else:
                bb.Merge(b)
    if bb is None:
        bb = fp.GetBoundingBox(False)
    return bb


def add_rule_area(board, bb, inflate, name):
    z = pcbnew.ZONE(board)
    z.SetIsRuleArea(True)
    z.SetDoNotAllowTracks(True)
    z.SetDoNotAllowVias(True)
    z.SetDoNotAllowPads(False)
    z.SetDoNotAllowZoneFills(False)
    z.SetDoNotAllowFootprints(False)
    z.SetLayer(pcbnew.F_Cu)
    z.SetZoneName(name)
    x0 = bb.GetLeft() - MM(inflate); y0 = bb.GetTop() - MM(inflate)
    x1 = bb.GetRight() + MM(inflate); y1 = bb.GetBottom() + MM(inflate)
    ol = z.Outline()
    ol.NewOutline()
    for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        ol.Append(x, y)
    board.Add(z)


def main(dst, placement_file=None):
    os.makedirs(dst, exist_ok=True)
    for f in (NAME + '.kicad_sch', 'fp-lib-table'):
        shutil.copy(os.path.join(SRC, f), dst)
    # sembol kütüphane tablosu (ERC'nin "kütüphane yok" uyarıları için; şema dosyasına dokunmaz)
    libs = sorted(set(re.findall(r'\(lib_id "([^:"]+):', open(os.path.join(SRC, NAME + '.kicad_sch'), encoding='utf-8').read())))
    with open(os.path.join(dst, 'sym-lib-table'), 'w') as f:
        f.write('(sym_lib_table\n  (version 7)\n')
        for l in libs:
            f.write(f'  (lib (name "{l}")(type "KiCad")(uri "${{KICAD10_SYMBOL_DIR}}/{l}.kicad_sym")(options "")(descr ""))\n')
        f.write(')\n')
    if True:
        subprocess.run([sys.executable, os.path.join(ROOT, 'araclar', 'kutuphane.py'),
                        os.path.join(SRC, NAME + '.pretty'), os.path.join(dst, NAME + '.pretty')], check=True,
                       capture_output=True)
    pl = json.load(open(placement_file)) if placement_file else {}
    pin2net = netlist(os.path.join(dst, NAME + '.kicad_sch'), os.path.join(dst, 'netlist.net'))

    nets = sorted(set(pin2net.values()))
    assign = {}
    for n in nets:
        refs = {r for (r, p), nn in pin2net.items() if nn == n}
        if n in GUC:
            assign[n] = 'Guc'
        elif refs & set(INCE_REFS):
            assign[n] = 'Ince'
    write_project(dst, [('Default', W_DEF), ('Guc', W_GUC), ('Ince', W_INCE)], assign)
    open(os.path.join(dst, NAME + '.kicad_dru'), 'w').write(DRU.replace('JAKPED', '0.2' if os.environ.get('SABIT', '0') == '1' else '0.1').replace('JAKKENAR', '0.2' if os.environ.get('SABIT', '0') == '1' else '0.5').replace("(min 0.3mm)))\n(rule \"TDA", "(min " + DRU_RN + "mm)))\n(rule \"TDA"))

    old = pcbnew.LoadBoard(os.path.join(SRC, NAME + '.kicad_pcb'))
    pcb_path = os.path.join(dst, NAME + '.kicad_pcb')
    if os.path.exists(pcb_path):
        os.remove(pcb_path)
    b = pcbnew.NewBoard(pcb_path)
    b.SetCopperLayerCount(2)
    netinfo = {}
    for n in nets:
        ni = pcbnew.NETINFO_ITEM(b, n)
        b.Add(ni)
        netinfo[n] = ni
    io = pcbnew.PCB_IO_KICAD_SEXPR()
    lib = os.path.join(dst, NAME + '.pretty')
    for of in old.GetFootprints():
        ref = of.GetReference()
        name = str(of.GetFPID().GetLibItemName())
        fp = io.FootprintLoad(lib, name)
        fp.SetFPID(pcbnew.LIB_ID(NAME, name))
        # R_ARALIK: eksenel dirençlerin bacak aralığı (ör. 15.24): gövde altından daha çok iz geçsin (parça köprü gibi)
        if name.startswith('R_Axial') and os.environ.get('R_ARALIK'):
            pit = float(os.environ['R_ARALIK']); dx = MM((pit - 10.16) / 2)
            for p in fp.Pads():
                if p.GetNumber() == '2':
                    p.SetPosition(pcbnew.VECTOR2I(MM(pit), 0))
            for g in fp.GraphicalItems():
                g.Move(pcbnew.VECTOR2I(dx, 0))
            fp.Reference().Move(pcbnew.VECTOR2I(dx, 0)); fp.Value().Move(pcbnew.VECTOR2I(dx, 0))
        fp.SetReference(ref)
        fp.SetValue(of.GetValue())
        fp.SetPath(of.GetPath())
        fp.SetAttributes(of.GetAttributes() & ~pcbnew.FP_EXCLUDE_FROM_BOM)
        for fld in fp.GetFields():
            if fld.GetName() == 'Description':
                fld.SetText('')
        b.Add(fp)
        x, y, a = pcbnew.ToMM(of.GetPosition().x), pcbnew.ToMM(of.GetPosition().y), of.GetOrientationDegrees()
        if ref in pl:
            x, y, a = pl[ref]
        fp.SetOrientationDegrees(a)
        fp.SetPosition(pcbnew.VECTOR2I(MM(x), MM(y)))
        # alan ve yazı konumlarını eski karttan al
        fp.Reference().SetVisible(of.Reference().IsVisible())
        fp.Value().SetVisible(False)
        for p in fp.Pads():
            n = pin2net.get((ref, p.GetNumber()))
            if n:
                p.SetNet(netinfo[n])
    # kenar
    if '_kenar' in pl:
        x0, y0, x1, y1 = pl['_kenar']
    else:
        bb = old.GetBoardEdgesBoundingBox()
        x0, y0 = pcbnew.ToMM(bb.GetLeft()) + 0.05, pcbnew.ToMM(bb.GetTop()) + 0.05
        x1, y1 = pcbnew.ToMM(bb.GetRight()) - 0.05, pcbnew.ToMM(bb.GetBottom()) - 0.05
    r = pcbnew.PCB_SHAPE(b)
    r.SetShape(pcbnew.SHAPE_T_RECT)
    r.SetStart(pcbnew.VECTOR2I(MM(x0), MM(y0)))
    r.SetEnd(pcbnew.VECTOR2I(MM(x1), MM(y1)))
    r.SetLayer(pcbnew.Edge_Cuts)
    r.SetWidth(MM(0.1))
    b.Add(r)
    # üst yüz (atlama telleri): parça gövdesi üstünden tel/geçiş yok
    for fp in b.GetFootprints():
        add_rule_area(b, body_bbox(fp), 0.3, 'govde_' + fp.GetReference())
    b.Save(pcb_path)
    b.Save(os.path.join(dst, NAME + '_bos.kicad_pcb'))
    print(f'kuruldu: {pcb_path}  kenar {x1 - x0:.1f} x {y1 - y0:.1f} mm, {len(nets)} ag, sinif: '
          f'Guc {sum(1 for v in assign.values() if v == "Guc")}, Ince {sum(1 for v in assign.values() if v == "Ince")}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
