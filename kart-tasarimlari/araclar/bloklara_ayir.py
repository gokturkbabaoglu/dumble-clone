#!/usr/bin/env python3
"""bloklara_ayir.py KART.kicad_pcb
Kart dışındaki yığını işlevsel bloklara göre gruplar (elle yerleşime yardım).
Ön panel parçalarına (J1, RV4, RV1, RV2, RV3, J2, D2) dokunmaz; kilitli parçaları taşımaz.
Her parçanın altına değerini ve bacak bağlantılarını, her bloğun etrafına User.Comments katmanında kesikli çerçeve ve blok adı çizer
(üretime gitmez). Kart alanına (y < YIGIN_Y) hiçbir şey koymaz.
"""
import re
import sys

import pcbnew

PANEL = {'J1', 'RV4', 'RV1', 'RV2', 'RV3', 'J2', 'D2'}

# Blok sırası = sinyal akışı (soldan sağa), sütun genişliği mm
BLOKLAR = [
    ('GİRİŞ / JFET', 34, 'J1 ve RV4 (DRIVE) arkasına',
     'JP1 R5 R6 Q1 R4 TR1 C9 C10'),
    ('LM386 + SW1', 42, 'RV1 (GAIN) arkasına',
     'U1 R7 R8 R9 C4 C8 C11 C12 C13 C14 CB1 CD1 P1 P2 P3'),
    ('TON (ISF)', 52, 'RV2 (ISF) arkasına',
     'R10 R11 R12 R13 R14 R15 R16 R17 R18 R19 R20 R21 R22 R30 R31 '
     'C15 C16 C17 C18 C19 C20 C26'),
    ('ÇIKIŞ / TDA2003', 46, 'RV3 (VOL) ve J2 arkasına',
     'U2 R23 R24 R25 R26 R27 R28 R29 C6 C7 C21 C22 C23 C24 C25 TB2'),
    ('GÜÇ', 40, 'sağ arka köşeye',
     'TB1 F1 P4 P5 D1 C1 C2 C3 C5 R1 R2 R3'),
]
MONTAJ = 'MH1 MH2 MH3 MH4 MH5'

X0 = 30.0          # yığının sol kenarı
YIGIN_Y = 150.0    # yığının üst kenarı (ön kenar y=126'nın altında)
ARA = 3.0          # parçalar arası boşluk
SUTUN_ARA = 6.0    # bloklar arası boşluk
YAZI_YUK = 9.0     # blok adı için üstte ayrılan yer
KATMAN = pcbnew.Cmts_User

MM = 1e6


def anahtar(ref):
    m = re.match(r'([A-Z]+)(\d+)', ref)
    # büyük parçalar önce: entegre/klemens, sonra C, sonra R
    sira = {'U': 0, 'Q': 1, 'TB': 2, 'D': 3, 'F': 4, 'TR': 5, 'JP': 6,
            'C': 7, 'CB': 8, 'CD': 8, 'R': 9, 'P': 10, 'MH': 11}
    return (sira.get(m.group(1), 5), m.group(1), int(m.group(2)))


def yazi(b, metin, x, y, boy):
    t = pcbnew.PCB_TEXT(b)
    t.SetText(metin)
    t.SetLayer(KATMAN)
    t.SetTextSize(pcbnew.VECTOR2I(int(boy * MM), int(boy * MM)))
    t.SetTextThickness(max(int(boy * 0.15 * MM), int(0.12 * MM)))
    t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    t.SetPosition(pcbnew.VECTOR2I(int(x * MM), int(y * MM)))
    b.Add(t)


def cerceve(b, x1, y1, x2, y2):
    r = pcbnew.PCB_SHAPE(b)
    r.SetShape(pcbnew.SHAPE_T_RECT)
    r.SetLayer(KATMAN)
    r.SetStart(pcbnew.VECTOR2I(int(x1 * MM), int(y1 * MM)))
    r.SetEnd(pcbnew.VECTOR2I(int(x2 * MM), int(y2 * MM)))
    r.SetWidth(int(0.3 * MM))
    try:
        r.SetLineStyle(pcbnew.LINE_STYLE_DASH)
    except Exception:
        pass
    b.Add(r)


GUC_AGLARI = {'GND': 'GND', '/V12': 'V12', '/V2': 'V2', '/V3': 'V3'}
NOT_BOY = 0.9      # not yazısı boyu, mm
NOT_YUK = 2 * NOT_BOY * 1.6 + 0.6   # iki satır not için parça altında ayrılan yer


def notlar(b):
    """Her parça için (değer, bacak bağlantıları) notu."""
    ag = {}
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.GetNetname():
                ag.setdefault(p.GetNetname(), set()).add(f.GetReference())
    sonuc = {}
    for f in b.GetFootprints():
        r = f.GetReference()
        parca = []
        for p in sorted(f.Pads(), key=lambda p: p.GetNumber()):
            n = p.GetNetname()
            if not n or n.startswith('unconnected'):
                continue
            if n in GUC_AGLARI:
                k = GUC_AGLARI[n]
            else:
                diger = sorted(ag[n] - {r}, key=anahtar)
                if not diger:
                    continue
                k = ' '.join(diger[:3]) + (' …' if len(diger) > 3 else '')
            if k not in parca:
                parca.append(k)
        sonuc[r] = (f.GetValue(), ' | '.join(parca))
    return sonuc


def yazi_genislik(metin, boy):
    return len(metin) * boy * 0.95 + 1.0


def yerlestir(fs, x0, y0, genislik, notu=None):
    """Raf dizilimi; bloğun alt kenarını döndürür. notu verilirse her parçanın altına not yazar."""
    x, y, satir = x0, y0, 0.0
    for f in fs:
        bb = f.GetBoundingBox(False, False)
        w, h = bb.GetWidth() / MM, bb.GetHeight() / MM
        n = notu.get(f.GetReference()) if notu else None
        if n:
            w = max(w, *(yazi_genislik(t, NOT_BOY) for t in n))
            h += NOT_YUK
        if x > x0 and x + w > x0 + genislik:
            x, y, satir = x0, y + satir + ARA, 0.0
        f.Move(pcbnew.VECTOR2I(int((x - bb.GetLeft() / MM) * MM),
                               int((y - bb.GetTop() / MM) * MM)))
        if n:
            ty = y + bb.GetHeight() / MM + 0.4 + NOT_BOY
            yazi(f.GetBoard(), n[0], x, ty, NOT_BOY)
            yazi(f.GetBoard(), n[1], x, ty + NOT_BOY * 1.6, NOT_BOY)
        x += w + ARA
        satir = max(satir, h)
    return y + satir


def main(yol):
    b = pcbnew.LoadBoard(yol)
    fp = {f.GetReference(): f for f in b.GetFootprints()}
    tum = set()
    for _, _, _, refs in BLOKLAR:
        tum |= set(refs.split())
    tum |= set(MONTAJ.split())
    eksik = set(fp) - PANEL - tum
    fazla = tum - set(fp)
    if eksik:
        sys.exit(f'Blok listesi kartla uyuşmuyor, listede olmayan parçalar: {sorted(eksik)}')
    tum -= fazla   # kartta olmayanlar (örn. elle-cizilen'de kaldırılan JP1) atlanır
    kilitli = [r for r in tum if fp[r].IsLocked()]
    if kilitli:
        sys.exit(f'Kilitli parçalar var, taşımadım: {sorted(kilitli)}')
    # yalnız kart dışında (yığında) duran parçalar taşınır
    kartta = [r for r in tum if fp[r].GetPosition().y / MM < 140]
    if kartta:
        sys.exit(f'Bu parçalar kart alanına konmuş, dokunmadım: {sorted(kartta)}')

    notu = notlar(b)
    x = X0
    alt_max = 0.0
    for ad, gen, nereye, refs in BLOKLAR:
        fs = sorted((fp[r] for r in refs.split() if r in fp), key=lambda f: anahtar(f.GetReference()))
        alt = yerlestir(fs, x + 2, YIGIN_Y + YAZI_YUK, gen - 4, notu)
        yazi(b, ad, x + 1.5, YIGIN_Y + 3.0, 3.0)
        yazi(b, '→ ' + nereye, x + 1.5, YIGIN_Y + 7.0, 1.6)
        cerceve(b, x, YIGIN_Y, x + gen, alt + 2)
        alt_max = max(alt_max, alt + 2)
        x += gen + SUTUN_ARA

    y = alt_max + 6
    fs = sorted((fp[r] for r in MONTAJ.split()), key=lambda f: anahtar(f.GetReference()))
    alt = yerlestir(fs, X0 + 2, y + YAZI_YUK, 60)
    yazi(b, 'MONTAJ DELİKLERİ', X0 + 1.5, y + 3.0, 3.0)
    yazi(b, '→ kasaya göre', X0 + 1.5, y + 7.0, 1.6)
    cerceve(b, X0, y, X0 + 64, alt + 2)

    pcbnew.SaveBoard(yol, b)
    print('tamam:', len(tum), 'parça', len(BLOKLAR) + 1, 'blok')


if __name__ == '__main__':
    main(sys.argv[1])
