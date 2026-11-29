#!/usr/bin/env python3
"""Büyük padli ayak izi kütüphanesi üretir.

Kullanım: kutuphane.py KAYNAK.pretty HEDEF.pretty

Ayak izi ADLARI şemadaki atamalarla aynı kalır (şema değişmesin diye);
yalnız ped boyu / aralığı değişir. Değişiklikler her ayak izinin
açıklamasına ve README'ye yazılır.
Kural: farklı pedler arası bakır boşluk >= 0.8 mm, halka >= 0.35 mm.
"""
import os, sys, shutil
import pcbnew

MM = pcbnew.FromMM


def V(x, y):
    return pcbnew.VECTOR2I(MM(x), MM(y))


def pads(fp):
    return {p.GetNumber(): p for p in fp.Pads()}


def set_pad(p, w, h=None, shape=None, drill=None):
    h = w if h is None else h
    p.SetSize(pcbnew.PADSTACK.ALL_LAYERS, V(w, h))
    if shape is not None:
        p.SetShape(pcbnew.PADSTACK.ALL_LAYERS, shape)
    if drill is not None:
        p.SetDrillSize(V(drill, drill))


def shift_graphics(fp, dx, dy=0):
    d = V(dx, dy)
    for g in fp.GraphicalItems():
        g.Move(d)


SABIT = os.environ.get('SABIT', '0') == '1'   # v12-final kuralları (2026-11-29)


def edit_sabit(name, fp):
    """v12-final: 2,54 mm aralıklı parçalarda oval ped 1,6x3,6 (uzun kenar bacak sırasına dik), TDA2003 2,6x3,4."""
    P = pads(fp)
    OV = pcbnew.PAD_SHAPE_OVAL
    if name.startswith('DIP-8'):
        for p in P.values():
            set_pad(p, 3.6, 1.6, OV, drill=0.8)
        return 'Oval ped 3,6x1,6 mm (uzun kenar sıraya dik), delik 0,8; sıradaki pedler arası 0,94 mm.'
    if name.startswith('Potentiometer_Bourns_3296W'):
        for p in P.values():
            set_pad(p, 1.6, 3.6, OV, drill=0.8)
        return 'Oval ped 1,6x3,6 mm (uzun kenar sıraya dik), delik 0,8; pedler arası 0,94 mm.'
    if name.startswith('TO-220-5'):
        for p in P.values():
            set_pad(p, 2.6, 3.4, OV)
        return 'Oval ped 2,6x3,4 mm (aynı sırada 0,8 mm, çaprazda ~0,76 mm boşluk: kullanıcı ped ölçüsü, DRU istisnası).'
    if name.startswith('PJ-324M'):
        set_pad(P['RN'], 2.4, 3.2)
        set_pad(P['R'], 2.6, 3.4)
        return 'R pedi 2,6x3,4 mm (2,5 mm hoparlör izinden geniş), RN 2,4x3,2; RN boşta, R-RN boşluğu istisna.'
    note = edit_eski(name, fp)
    if name.startswith('LED_D5.0mm'):
        for p in P.values():
            set_pad(p, 1.6, 3.6, OV, drill=0.8)
        note = note.replace('Ped 1,74x3,2 mm (2,54 mm aralıkta 0,8 mm boşluk).', 'Oval ped 1,6x3,6 mm (uzun kenar sıraya dik), pedler arası 0,94 mm.')
    return note


def edit(name, fp):
    return edit_sabit(name, fp) if SABIT else edit_eski(name, fp)


def edit_eski(name, fp):
    """Ayak izine göre değişiklik. Dönüş: açıklamaya eklenecek not."""
    P = pads(fp)
    if name.startswith('DIP-8'):
        # 2,54 mm sıra: ped eni 1,74 -> aradaki bakır boşluk tam 0,8 mm
        for p in P.values():
            set_pad(p, 3.4, 1.74)
        return 'Ped 3,4x1,74 mm; yönlendirmeden sonra yer varsa 4,0 mm uzatılır (2,54 mm aralıkta 0,8 mm boşluk).'
    if name.startswith('LED_D5.0mm'):
        for p in P.values():
            set_pad(p, 1.74, 3.2, drill=0.8)
        note = 'Ped 1,74x3,2 mm (2,54 mm aralıkta 0,8 mm boşluk).'
        if os.environ.get('LED_TERS', '1') == '1' and '1' in P and '2' in P:
            # K ve A pedlerinin yeri değişir (gövde aynı yerde): GND (K) bacağı sola; LED ters yönde takılır
            a, c = P['1'].GetPosition(), P['2'].GetPosition()
            P['1'].SetPosition(c); P['2'].SetPosition(a)
            for g in fp.GraphicalItems():
                if g.GetClass() == 'PCB_TEXT' and g.GetText() in ('K', 'A'):
                    q = g.GetPosition(); g.SetPosition(pcbnew.VECTOR2I(-q.x, q.y))
            note += ' K (ped 1, kısa bacak) SOLDA, A SAĞDA: kaynak ayak izine göre bacaklar yer değiştirdi; LED serigrafideki K/A harflerine göre takılır.'
        return note
    if name.startswith('Potentiometer_Bourns_3296W'):
        for p in P.values():
            set_pad(p, 1.74, 3.2)
        return 'Ped 1,74x3,2 mm (2,54 mm aralıkta 0,8 mm boşluk).'
    if name.startswith('TO-92'):
        # Orta bacak 2,54 mm geriye (yuvarlak tarafa) bükülür: üçgen dizilim.
        P['2'].SetPosition(V(2.54, -2.54))
        for n, p in P.items():
            set_pad(p, 2.5, 2.5, drill=0.8)
            p.SetShape(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.PAD_SHAPE_CIRCLE)
        for g in fp.GraphicalItems():
            if g.GetLayer() == pcbnew.F_CrtYd and g.GetShape() == pcbnew.SHAPE_T_SEGMENT:
                s, e = g.GetStart(), g.GetEnd()
                if s.y < MM(-2.0):
                    s.y = MM(-4.1)
                if e.y < MM(-2.0):
                    e.y = MM(-4.1)
                g.SetStart(s); g.SetEnd(e)
        return ('ORTA BACAK 2,54 mm GERİYE BÜKÜLÜR (üçgen dizilim: 1=(0,0) 2=(2,54;-2,54) 3=(5,08;0)); '
                'ped Ø2,5 mm, boşluk ≥1,09 mm.')
    if name.startswith('TO-220-5'):
        for p in P.values():
            set_pad(p, 2.4, 3.0)
            p.SetShape(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.PAD_SHAPE_OVAL)
        return 'Ped 2,4x3,0 mm oval (aynı sırada 1,0 mm, çaprazda 1,14 mm boşluk).'
    if name.startswith('CP_Radial_D5.0mm_P2.00mm') or name.startswith('CP_Radial_D6.3mm_P2.50mm'):
        old = P['2'].GetPosition().x
        dx = 3.5 - pcbnew.ToMM(old)
        P['2'].SetPosition(V(3.5, 0))
        shift_graphics(fp, dx / 2)
        for n, p in P.items():
            set_pad(p, 2.7, 2.7, drill=0.8)
            if n != '1':
                p.SetShape(pcbnew.PADSTACK.ALL_LAYERS, pcbnew.PAD_SHAPE_CIRCLE)
        return ('BACAK ARALIĞI 3,5 mm (ad şemayla eşleşsin diye korundu; bacaklar hafif açılarak takılır); '
                'ped Ø2,7 mm, boşluk 0,8 mm.')
    if name.startswith('CP_Radial_D8.0mm'):
        for p in P.values():
            set_pad(p, 2.7, 2.7)
        return 'Ped Ø2,7 mm (3,5 mm aralıkta 0,8 mm boşluk).'
    if name.startswith('CP_Radial_D10.0mm'):
        for p in P.values():
            set_pad(p, 3.6, 3.6)
        return 'Ped Ø3,6 mm.'
    if name.startswith('CP_Radial_D12.5mm'):
        for p in P.values():
            set_pad(p, 3.8, 3.8)
        return 'Ped Ø3,8 mm.'
    if name.startswith('C_Rect') or name.startswith('C_Disc') or name.startswith('R_Axial'):
        for p in P.values():
            set_pad(p, 3.6, 3.6)
        return 'Ped Ø3,6 mm.'
    if name.startswith('Pot_WH148'):
        for p in P.values():
            set_pad(p, 4.0, 4.0)
        return 'Ped Ø4,0 mm (5 mm aralıkta 1,0 mm boşluk).'
    if name.startswith('TerminalBlock') or name.startswith('Sigorta') or name.startswith('D_DO-201'):
        for p in P.values():
            set_pad(p, 4.0, 4.0)
        return 'Ped Ø4,0 mm.'
    if name.startswith('SolderWire') or name.startswith('Tel_Kopru'):
        for p in P.values():
            set_pad(p, 3.6, 3.6)
        return 'Ped Ø3,6 mm.'
    if name.startswith('PJ-324M'):
        # RN boşta (bağlantısız) ve R'ye çok yakın; köprü olsa da zararsız (DRC istisnası, README).
        set_pad(P['RN'], 2.4, 3.2)
        set_pad(P['R'], 2.4, 3.2)
        return 'R ve RN pedi 2,4x3,2 mm (halka 0,4 mm); RN boşta, R-RN boşluğu istisna.'
    return ''


def main(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    io = pcbnew.PCB_IO_KICAD_SEXPR()
    for fn in sorted(os.listdir(src)):
        if not fn.endswith('.kicad_mod'):
            continue
        name = fn[:-10]
        fp = io.FootprintLoad(src, name)
        note = edit(name, fp)
        if note:
            fp.SetLibDescription((fp.GetLibDescription() + ' | v6: ' + note).strip(' |'))
        io.FootprintSave(dst, fp)
        print(f'{name}: {note or "değişmedi"}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
