#!/usr/bin/env python3
"""Sürüm README'si: rapor.py KLASOR "başlık / değişiklik notu" """
import json, os, sys, datetime

NAME = 'amfi_yeni'


def main(d, note):
    st = json.load(open(os.path.join(d, 'istatistik.json')))
    drc = json.load(open(os.path.join(d, 'drc.json')))
    v = drc['violations']
    silk = [x for x in v if x['type'].startswith('silk')]
    other = [x for x in v if not x['type'].startswith('silk')]
    sec = json.load(open(os.path.join(d, 'secim.json'))) if os.path.exists(os.path.join(d, 'secim.json')) else {}
    ver = os.path.basename(os.path.abspath(d))
    L = []
    L.append(f'# Kart {ver} — 12 V gitar amfisi, tek yüz (B.Cu)\n')
    L.append(f'Üretim: {datetime.date.today().isoformat()} · Durum: **HOLD** (baskı denenmedi)\n')
    L.append(note + '\n')
    L.append('## Özet\n')
    L.append('| Konu | Değer |\n|---|---|')
    L.append(f'| Kart boyutu | {st["kart_mm"][0]} × {st["kart_mm"][1]} mm |')
    L.append(f'| En ince alt iz | {st["en_ince_iz_mm"]} mm |')
    dist = ', '.join(f'{k} mm: %{v}' for k, v in st['genislik_dagilimi_yuzde'].items())
    L.append(f'| İz genişliği dağılımı (uzunluk) | {dist} |')
    thick = sum(v for k, v in st['genislik_dagilimi_yuzde'].items() if float(k) >= 2.0)
    L.append(f'| ≥ 2 mm iz oranı | %{thick:.1f} |')
    # fiziksel tel sayısı: uç uca bağlı parçalar tek tel
    par = {}
    def f(x):
        while par.setdefault(x, x) != x:
            x = par[x]
        return x
    for (n, a, b2, l) in st['teller']:
        ka, kb = (n, round(a[0], 2), round(a[1], 2)), (n, round(b2[0], 2), round(b2[1], 2))
        par[f(ka)] = f(kb)
    ncomp = len({f(k) for k in list(par)})
    toplam = sum(l for (n, a, b2, l) in st['teller'])
    L.append(f'| Atlama teli | {ncomp} tel ({len(st["teller"])} düz parça, toplam {toplam:.0f} mm), {st["gecis_deligi"]} tel deliği (Ø2,6 mm ped / 0,9 mm delik; GÜÇ tellerinde Ø3,2 / 1,3 mm) |')
    L.append(f'| DRC | {len(other)} ihlal, {len(drc["unconnected_items"])} bağlantısız, şema eşliği {len(drc["schematic_parity"])} |')
    L.append(f'| Serigrafi uyarısı | {len(silk)} (baskıda serigrafi yok; yalnız yerleşim PDF\'ini etkiler) |')
    if sec:
        L.append(f'| Freerouting | seçilen üst yüz maliyeti {sec.get("secilen_cost")} ({len(sec.get("sonuclar", {}))} deneme) |')
    L.append('')
    L.append('## Kurallar (kullanıcı) ve uygulanışı\n')
    L.append('- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.')
    SAB = os.environ.get('SABIT', '0') == '1'
    if SAB:
        L.append('- Boşluk ≥ 0,8 mm, kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).')
        L.append('- **Sabit iz genişliği** (boğum yok, her iz baştan sona tek genişlik): güç izleri 2,5 mm (V12, V2, V3, besleme girişi TB1→F1→anahtar→D1, TDA2003 çıkışı → C25 → hoparlör/J2/TB2), geri kalan her şey 2,0 mm. İstisnalar: V2\'nin U1.6 pedine giren son parçası 2,0 mm; TDA2003 geri besleme kolu U2.4 → R25 (akımı ihmal edilir, hoparlör yolu değil) 2,0 mm, U2\'nin üst sırasının üstünden geçer.')
        L.append('- 2,54 mm aralıklı parçalarda (U1 DIP-8, TR1 3296W, D2 LED) **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik; iz 2,0 mm kalır ve pede **uzun ucundan** girer (iz ucu ped merkezinden ~1,6 mm uzakta, ped ucunda biter; merkeze kadar giderse komşu pede 0,74 mm kalırdı). Pinler arasından iz geçmez.')
        L.append('- TDA2003 (U2) pedi 2,6×3,4 mm oval; aynı sıradaki pedler arası 0,8 mm, çaprazda ~0,76 mm (DRU istisnası 0,7 mm — kullanıcının verdiği ped ölçüsünden). Diğer bütün pedler bağlandıkları izden geniş (J2.R 2,6 mm > 2,5 mm hoparlör izi).')
        L.append('- Damla birleşimi (teardrop) ve sonradan ped büyütme bu sürümde YOK (tek genişlik ve oval ped kuralı).')
    else:
        L.append('- Boşluk ≥ 0,8 mm (genişletmede önce ≥ 1,0 mm denendi), kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).')
    if not SAB:
        L.append('- İzler 1,5 mm ile yönlendirildi, sonra sığan yerde genişletildi: besleme/hoparlör ağları için hedef 3,0 mm, diğerleri 2,5 mm; sığmayan yerlerde daha ince kalır (gerçek değerler: `inceleme/ag_iz_genislikleri.tsv`).')
    sap = False
    try:
        import pcbnew as _pc
        _b = _pc.LoadBoard(os.path.join(d, NAME + '.kicad_pcb'))
        _p = [q for q in _b.FindFootprintByReference('U2').Pads() if q.GetNumber() == '3'][0]
        sap = any(x.Type() == _pc.PCB_TRACE_T and x.GetNetname() == 'GND' and x.GetLayer() == _pc.B_Cu and
                  (_p.HitTest(x.GetStart()) or _p.HitTest(x.GetEnd())) for x in _b.GetTracks())
    except Exception:
        pass
    L.append('- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,5 mm — kartta 1,5 mm altında bakır yok —, pedlere tam bağlantı — termal kol yok). ' +
             ('U2.3 (TDA2003 GND) pininden aşağı sabit GND saplaması: sıkışık TO-220 pin dizisinde kaplamanın pine ulaşmasını garanti eder.' if sap else
              'U2.3 (TDA2003 GND) pini kaplamaya doğrudan bağlı (ayrı saplama izi yok).'))
    L.append('- Teller üst yüzde (F.Cu) çizili. Kural: her tel TEK düz parça' + (', **yalnız yatay ya da dikey**' if SAB else '') + ', en fazla 25 mm; hiçbir komponente (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez (`araclar/telkural.py` ile denetlendi).\n')
    L.append('## Bilinçli DRC istisnaları\n')
    L.append('- J1/J2 ön panel jak pedleri kart kenarına 1 mm\'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).')
    L.append('- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm' + (' (R pedi 2,6 mm\'ye büyüdü, ~0,15 mm)' if SAB else '') + ': RN boşta pin; köprü olsa da devre değişmez.')
    if SAB:
        L.append('- Jak çevresi (J1/J2 courtyard içi) bakır–kenar 0,2 mm: J2.S pedi zaten kenara ~0,25 mm; pede giren iz de o bölgede.')
        L.append('- U2 (TDA2003) kendi pedleri arası 0,7 mm (çapraz komşu ~0,76 mm).')
    MISM = len(L); L.append('')
    L.append('- Ayrıca yok sayılanlar: `missing_courtyard` (vida delikleri ve tel pedleri gibi gövdesiz öğeler), `track_not_centered_on_via` (tel deliğine bağlanan alt saplama eksenden kayık ama bakırla tam örtüşüyor), `footprint_filters_mismatch` / `footprint_type_mismatch` (kütüphane meta verisi; şema eşliğini etkilemez).')
    shared = []; thick = set()
    try:
        import pcbnew
        b = pcbnew.LoadBoard(os.path.join(d, NAME + '.kicad_pcb'))
        lib = os.path.join(d, NAME + '.pretty')
        for fp in b.GetFootprints():
            ref = pcbnew.FootprintLoad(lib, str(fp.GetFPID().GetLibItemName()))
            if ref is None:
                continue
            ld = {p.GetNumber(): p.GetDrillSize().x for p in ref.Pads()}
            for p in fp.Pads():
                if p.GetNumber() in ld and p.GetDrillSize().x > ld[p.GetNumber()] and p.GetDrillSize().x >= pcbnew.FromMM(1.19):
                    shared.append(f'{fp.GetReference()}.{p.GetNumber()} ({pcbnew.ToMM(p.GetPosition().x):.1f}, {pcbnew.ToMM(p.GetPosition().y):.1f})')
        for t in b.GetTracks():
            if t.Type() == pcbnew.PCB_TRACE_T and t.GetLayer() == pcbnew.F_Cu and t.GetWidth() >= pcbnew.FromMM(1.5):
                for q in (t.GetStart(), t.GetEnd()):
                    thick.add((round(pcbnew.ToMM(q.x), 1), round(pcbnew.ToMM(q.y), 1)))
    except Exception as e:
        shared = ['(okunamadı: %s)' % e]
    if shared:
        L[MISM] = '- `lib_footprint_mismatch` yok sayıldı: bazı tel uçları parça pedinin deliğini paylaşıyor (delik 1,2 mm\'ye büyütüldü; tel ve bacak aynı delikte lehimlenir). Listesi aşağıda.\n'
    else:
        L[MISM] = '- `lib_footprint_mismatch` yok sayıldı: KiCad kütüphanesi ile karttaki ayak izleri arasındaki fark kasıtlı (pedler büyütüldü, ortak delik yok; tüm tel uçları geçiş deliği).\n'
    if shared:
        L.append('### Ortak delikli pedler (tel ucu + parça bacağı aynı delikte, delik 1,2 mm)\n')
        for x in shared:
            L.append(f'- {x}')
        L.append('')
    L.append('## Montaj notları (ayak izi geometrisi değişenler)\n')
    L.append('- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245\'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.')
    L.append('- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.')
    if SAB:
        L.append('- DIP-8 (U1), 3296W trimer (TR1) ve LED (D2): oval ped 1,6×3,6 mm, delik 0,8 mm (pedler arası 0,94 mm). LED: K (kısa bacak) SOLDA.\n')
    else:
        L.append('- DIP-8, 3296W trimer ve LED: 2,54 mm aralıkta ped 1,74 mm (aradaki boşluk tam 0,8 mm).\n')
    L.append('## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)\n')
    L.append('Her satır tek parça teldir (GÜÇ TELİ yazanlar kalın kablo, ötekiler zil teli). Montajdan sonra her GND telinin iki ucunu multimetreyle kontrol edin. Uçların ikisi de geçiş deliği; teller düz (büküm yok). Tel numaraları `06-teller-ustten.pdf` içinde tellerin yanında yazar.\n')
    L.append('| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |\n|---|---|---|---|---|---|---|')
    segs = st['teller']
    adj = {}
    kk = lambda n, q: (n, round(q[0], 2), round(q[1], 2))
    for i2, (n, a, b2, l) in enumerate(segs):
        adj.setdefault(kk(n, a), []).append(i2); adj.setdefault(kk(n, b2), []).append(i2)
    seen = set(); wires = []
    for i2 in range(len(segs)):
        if i2 in seen:
            continue
        comp = []; stack = [i2]; seen.add(i2)
        while stack:
            k2 = stack.pop(); comp.append(k2)
            n, a, b2, l = segs[k2]
            for q in (a, b2):
                for m in adj[kk(n, q)]:
                    if m not in seen:
                        seen.add(m); stack.append(m)
        n = segs[comp[0]][0]
        deg = {}
        for k2 in comp:
            for q in (segs[k2][1], segs[k2][2]):
                deg[kk(n, q)] = deg.get(kk(n, q), 0) + 1
        ends = [q for q, c in deg.items() if c == 1]
        bends = [q for q, c in deg.items() if c == 2]
        # uçtan uca sırala
        order = []
        if ends:
            cur = ends[0]; prev = None; used = set()
            order.append(cur)
            while True:
                nxt = None
                for k2 in adj[cur]:
                    if k2 in used or k2 not in comp:
                        continue
                    used.add(k2); a, b2 = kk(n, segs[k2][1]), kk(n, segs[k2][2]); nxt = b2 if a == cur else a; break
                if nxt is None:
                    break
                order.append(nxt); cur = nxt
        length = sum(segs[k2][3] for k2 in comp)
        wires.append((n, order, length))
    gnd_note = 'ZORUNLU: GND adalarını birleştirir'
    try:
        YEDEK = json.load(open(os.path.join(d, 'guctel.json'))).get('yedek_ince', [])
    except Exception:
        YEDEK = []
    for i2, (n, order, length) in enumerate(sorted(wires, key=lambda w: (-round(w[2], 1), min((round(q[1], 2), round(q[2], 2)) for q in w[1]) if w[1] else (0, 0))), 1):
        f2 = lambda q: f'{q[1]:.1f}, {q[2]:.1f}'
        e1 = f2(order[0]) if order else '-'; e2 = f2(order[-1]) if order else '-'
        bk = '; '.join(f2(q) for q in order[1:-1]) or '—'
        guc = order and (round(order[0][1], 1), round(order[0][2], 1)) in thick
        yed = order and any({(round(order[0][1], 1), round(order[0][2], 1)), (round(order[-1][1], 1), round(order[-1][2], 1))} ==
                            {(round(y[0], 1), round(y[1], 1)), (round(y[2], 1), round(y[3], 1))} for y in YEDEK)
        note = ('**GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), ' + ('güç katı GND akımını taşır' if n == 'GND' else ('hoparlör akımını taşır' if n in ('Net-(C25-Pad2)', 'Net-(C25-Pad1)', 'Net-(TB2-Pin_1)') else 'besleme akımını taşır')) if guc
                else ('YEDEK — bir GÜÇ TELİ ile aynı iki GND adasını bağlar (ince zil teli yeterli; sökmeyin)' if yed
                      else (gnd_note if n == "GND" else "")))
        L.append(f'| T{i2} | {n} | {e1} | {bk} | {e2} | {length:.1f} | {note} |')
    L.append('')
    L.append('## Dosyalar\n')
    L.append('- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)')
    L.append('- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.')
    L.append('- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller')
    L.append('- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)')
    L.append('- `onizleme.png` — kart önizlemesi')
    open(os.path.join(d, 'README.md'), 'w').write('\n'.join(L) + '\n')
    print('README yazıldı')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else '')
