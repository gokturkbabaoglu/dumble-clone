# Bağımsız PCB inceleme raporu: kart v7 (v6 + inceleme düzeltmeleri)

## 1. Özet ve karar

- **Şemaya uyum ve pin eşlemesi doğru.** `netlist.net` içindeki 50 ağın tamamını `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. DRC'de bakır ihlali, bağlantısız eleman ya da şema farkı yok.
- **v6 raporundaki dört düzeltme dosyalarda doğru uygulanmış:**
  - Tel ucu olan 4 pedin deliği 1,2 mm'ye büyütülmüş.
  - T17 ve iki via'sı kaldırılmış; J2.R bakırla düzgün bir T birleşimine bağlanmış.
  - README'deki kaplama şeridi ifadesi düzeltilmiş.
- **Önceki ÖNEMLİ #2 hâlâ açık:** güç katının GND dönüşü T6 ve T13 tellerinden geçiyor. Tasarımcı bunu README'de "BİLİNEN AÇIK" olarak yazmış.
- **Önceki KÜÇÜK bulgular aynen duruyor:** R25.2 soğutucu alanının içinde, hoparlör yolunda 1,5 mm'lik boğaz var, T1 teli uzun.

**Karar: DÜZELTME GEREK.** Kritik bir elektrik hatası bulmadım. En azından T6 ve T13 için kalın tel kullanılmalı ve R25/soğutucu çakışması çözülmeli.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v6 incelemesi)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | 4 tel ucu 0,8 mm delikli parça pedinde | **Düzeltildi.** R1.2, R21.1, R30.2 ve R27.2 artık 1,20 mm. Matkap dosyasında dördü de T7 (1,2 mm) takımında. README'deki ortak delik listesi 7 pedle tam. 25 via'nın hepsi T2 (0,9 mm) takımında; via sayısı istatistikle aynı (25). | `pedler.tsv` 88, 113, 126, 134; `amfi_yeni.drl` 22, 200–211, 156–181; `README.md` 34–42 |
| 2 | Güç katı GND dönüşü telde (T6, T13) | **Düzeltilmedi (tasarımcı kabul ediyor).** C25-Pad2 izi C25.2 (204,5; 54,5) noktasından x=202 boyunca aşağı iniyor, sonra çapraz gidip (179,6; 113) noktasındaki J2.T'ye ulaşıyor. Bu iz TB1.2'yi (197,58; 81,5), TB2.2'den (191,08; 112,5) ayırıyor. T13 (186; 92 → 192; 96) bu çaprazın iki yanına bağlanıyor: x=186'da iz y≈96,9'da, x=192'de y≈90,9'da. | `.kicad_pcb` 35742–35859; vialar 35468, 35492, 35532, 35484; `README.md` 5 |
| 3 | T17 gereksiz, keskin kesişim | **Düzeltildi.** J2.R (172,4; 117,4) → (174; 115,8) → (174; 112) yolu 2,0 mm genişlikte ve 45°. Buradan 2,5 mm'lik izin (165 → 178,6, y=112) üstünde T birleşimi yapıyor. O bölgede via yok. | `.kicad_pcb` 35710–35739, 35774; `amfi_yeni.drl` T2 listesi |
| 4 | RV2.2 → RV3.3 çok uzun | **Aynı.** 104,7 mm bakır + 49,3 mm tel (T1). | `ag_iz_genislikleri.tsv` 51–52 |
| 5 | Hoparlör yolunda 1,5 mm boğaz | **Aynı.** (187,68; 95,23) → (183,64; 99,27), genişlik 1,5. R3.2'ye kadar boşluğu elle hesapladım: ≈0,81 mm. | `.kicad_pcb` 35806–35811 |
| 6 | Soğutucu alanı R25.2 ile çakışıyor | **Aynı.** U2 Dwgs.User dikdörtgeni kartta x 174,6–196,6, y 21,98–35,98 alanına düşüyor. R25.2 (176,16; 33,5) bu alanın içinde ve U2 çıkış ağında (C25-Pad1). | Ayak izi 216–225; `.kicad_pcb` 26695; `pedler.tsv` 122 |
| 7 | README çelişkileri | **Kısmen düzeltildi.** (a) Kaplama şeridi artık "1,0 mm" ve `min_thickness 1` ile tutarlı. (c) Ortak delik listesi tam. (d) `.kicad_pro` ve `RAPOR.md` için açıklama eklenmiş. Kalan çelişki: 5. satır "GND telleri 10 adet" diyor, tabloda 9 GND teli var (10 düz parça). | `README.md` 5, 25, 58–69, 75–78; `.kicad_pcb` 40794 |
| 8 | Teller çok | **Hafif iyileşti.** 17 tel / 205,8 mm iken 16 tel / 201,8 mm oldu; via 27'den 25'e indi. | `istatistik.json` 15–17 |
| 9–11 | NOT'lar (P4/P5 konumu, giriş katı, kutup işareti, MH pedleri) | **Aynı.** | `pedler.tsv` 60–61, 74–86 |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **Güç ve hoparlör GND dönüşü hâlâ T6 (9,5 mm) ve T13 (7,2 mm) zil tellerinden geçiyor.** U2.3/C7.2/C2.2 adası TB1.2'ye T6 ile, TB2.2 ise TB1.2 adasına T13 ile bağlı. Telin direnci düşük olduğu için elektriksel kayıp küçük. Asıl risk mekanik ve lehim kaynaklı: tel koparsa ya da soğuk lehim olursa U2'nin GND akımı başka teller ve küçük sinyal adaları üzerinden dolaşır. Bu da uğultu, osilasyon ve hasar riski demek. | Düzeltme tablosu #2; `README.md` 61, 68 | **Tercih edilen:** C25-Pad2 izini TB1.2–TB2.2 hattını kesmeyecek şekilde yeniden yönlendirin. Örneğin izi x>205 tarafından ya da TB2'nin altından J2'ye indirin. **Asgari çözüm:** T6 ve T13'ü ≥0,5 mm² çok telli kabloyla yapın ve README'de "güç teli" olarak işaretleyin. |
| 2 | KÜÇÜK | **R25.2 soğutucu alanının içinde** (U2 çıkışı). TDA2003'ün tırnağı GND'dir; soğutucu bacağa ya da pede değerse çıkış GND'ye kısa devre olur. U2 gövdesi kart kenarına ≈0,8 mm (gövde y=30,78, kenar y=30). | Ayak izi Dwgs.User `(-7.6 -17)–(14.4 -3)` ve F.Fab `(-1.6 -8.2)–(8.4 -3.8)`; U2 `(at 182.219 38.978)`; `pedler.tsv` 122 | R25'i x<174 olacak şekilde sola kaydırın ya da gerçek soğutucu ölçüsüyle doğrulayın. Ölçü çizimi klasörde yok. |
| 3 | KÜÇÜK | **Hoparlör yolunda 1,5 mm'lik boğaz** (≈5,7 mm uzunluk), R3.2'ye ≈0,81 mm. Kural sağlanıyor ama "tercihen ≥2 mm" değil. Asitte bu noktada alttan yenme payı az. | `.kicad_pcb` 35806–35811 | R3'ü 1–2 mm kaydırıp bu parçayı 2,5 mm yapın. |
| 4 | KÜÇÜK | **T1 teli 49,3 mm ve 4 bükümlü** (RV2.2 → RV3.3). Bu ağ yüksek empedanslı bir sinyal taşıyor. Kartın en uzun teli bu; "az ve kısa" kuralına en çok ters düşen tel. | `README.md` 56; `istatistik.json` 260–317 | Pot sırasına paralel, ~30 mm'lik bir bakır yol ya da kısa tel kullanın. |
| 5 | KÜÇÜK | **README tutarsızlığı:** 5. satır "GND telleri 10 adet, 93,3 mm" diyor. Tabloda 9 GND teli var: T3, T4, T5, T6, T7, T10, T12, T13, T14. 10 olan sayı, T3'ün iki parçası ayrı sayıldığı için düz parça sayısı. | `README.md` 5, 56–71; `istatistik.json` 19–138 | "9 tel (10 parça)" diye düzeltin. |
| 6 | NOT | **Ortak deliklerde pay dar.** 1,2 mm deliğe DIN0207 bacağı (~0,6 mm) ile 0,5 mm zil teli birlikte giriyor; toplam ≈1,1 mm. | `amfi_yeni.drl` T7; `README.md` 32–42 | Tel çapı ≤0,5 mm olsun. Önce bacağı takın, teli yandan lehimleyin. |
| 7 | NOT | **`secim.json` son kartı yansıtmıyor.** Seçilen deneme için "baglantisiz": 1 ve "basarisiz: Net-(C25-Pad2)" yazıyor. Son `drc.json` ise `unconnected_items: []`. Bunu sonradan yapılan bir el düzeltmesinin izi olarak yorumluyorum; doğrulamadım. | `secim.json` 8, 27; `drc.json` 38 | Yalnız bilgi amaçlı. |
| 8 | NOT | **Giriş katı ile güç katı arasında mesafe iyi.** J1 → R5 → Q1 x≈40–55'te, güç katı x>155'te. TDA2003 giriş ağı (C21-Pad1) ise 108,1 mm ve kartı çapraz geçiyor. | `ag_iz_genislikleri.tsv` 24, 33, 42 | Uğultu olursa önce #1'e bakın. |
| 9 | NOT | D2 ve Q1'de bakırda kutup işareti yok (D2'nin iki pedi de oval). MH pedleri Ø6,4 ve ağsız. | `pedler.tsv` 60–61, 74–78, 84–86 | Montajda yerleşim PDF'ini kullanın. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını karşılaştırdım (`netlist.net` 5313–6478 ile `pedler.tsv`); hepsi eşleşiyor.
  - GND'de 36 düğüm var, `pedler.tsv`'de de 36 GND pedi.
  - J2.RN boşta (`unconnected-(J2-PadRN)`).
  - İstenen parçaları tümüyle kontrol ettim: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1.
- **LM386 (U1):** 1 = R8.1, 2 = GND, 3 = P2/R7.1/RV1.2, 4 = GND, 5 = C14.1/R9.1, 6 = /V2, 7 = C12.1, 8 = C11.2.
  - Dizilim üstten saat yönünün tersine: 1–4 y=88'de x artarak, 5–8 y=80,38'de x azalarak.
  - Ped 1 yuvarlatılmış kare.
- **TDA2003 (U2):** 1 = C22.1, 2 = R25.1/R26.1, 3 = GND, 4 = C25.1/R25.2/R27.1, 5 = /V12.
- **Q1:** Şemada 1 = G, 2 = S, 3 = D; ayak izinde aynı ped numaraları. Serigrafideki D/S/G harfleri doğru pedlerin yanında (`hepsi_ustten.png`). S, G'ye göre (−2,54; −2,54) kayık; pedler arası boşluk ≈1,09 mm.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C12, C14, C22, C23 ve C25'te ped 1 (yuvarlatılmış kare, +) DC olarak yüksek tarafta. Küçük elektrolitlerde bacak aralığı 3,5 mm.
- **Diyotlar:**
  - D1: ped 1 = K = /V12 (178; 70,5), ped 2 = A = P5.
  - D2: ped 1 = K → GND, ped 2 = A → R3.2.
- **Besleme yolu:** TB1.1 → F1.1 (3,0 mm), F1.2 → P4 (3,0 mm), P5 → D1.A (3,0 mm). V12 tamamı 2,0 mm ve telsiz.
- **Hoparlör sinyal yolu:** Telsiz; en ince yer 1,5 mm (bulgu #3). C25-Pad1 en ince 1,8 mm; bu parça y=32,03'te, kenara 1,13 mm.
- **Teller (16 tel, 25 parça):**
  - Uçlar: 25 via'nın her biri bağlı olduğu telle aynı ağda. Ped ucları (R1.2, R17.2, R21.1, R22.2, R27.2, R29.2, R30.2) hep 1,2 mm.
  - Kesişme: Tellerin x/y aralıklarını karşılaştırdım; kesişen tel yok.
  - Gövde ve ped mesafelerini elle hesapladım:
    - T2: C7 gövdesine ≥4,3 mm, C24 gövdesine ≥3 mm, C25 gövdesine ≥4,9 mm.
    - T4: D1 gövdesine ≈1,6 mm, D1.2 pedine ≈1,4 mm.
    - T6: C2 gövdesine ≈1,6 mm, C7 gövdesine ≈1,3 mm.
    - T7: C23 gövdesine ≈1,8 mm.
    - T8: R30 ve R21 gövdelerinin dışında.
    - T9: C17 gövdesine ≈1,2 mm.
    - T12: via'sı CD1 gövdesine ≈0,55 mm; üstünde değil.
    - T15 ve T10: pot gövdelerine (y≥116,5) uzak.
  - Sonuç: Hiçbir tel bir gövdenin ya da başka bir pedin üstünden geçmiyor.
- **DRC ve ERC:**
  - DRC'de `violations` 210 kayıt, hepsi `silk_*`. `unconnected_items` ve `schematic_parity` boş.
  - ERC'deki 122 kaydın hepsi `lib_symbol_issues`.
  - `.kicad_dru` istisnaları gerekçeli: J1/J2 kenar, J2 RN.
- **Kaplama:** GND_kaplama alanı 31–214 / 31–125; `min_thickness 1`; pedlere tam bağlantı (termal kol yok). Kenar ≥1 mm.
- **Kenar boşlukları:** Kenar ≥1 mm; tek istisna J2.S (≈0,2 mm), kurala uygun. U2'nin pedleri ve R25 kenarın içinde.
- **Ön panel sırası (x değerleri):** J1 (≈41) → RV4 (64) → RV1 (86) → (SW1 pedleri P1–P3) → RV2 (129) → RV3 (153) → J2 (≈175) → D2 (190). Güç anahtarı kablo pedleri P4/P5'te.
- **Lazer PNG:**
  - Aynalı: MH2 sol üstte, yazı ters okunuyor.
  - Negatif: siyah = bakırsız alan; kart dışı da siyah.
  - 50 mm cetvel ölçüsü 1000 dpi'da ≈49,9 mm tutuyor.
  - Sayfa A4 yatay (11693×8269 piksel).
  - Ped merkezlerinde matkap noktası var.

## 5. Doğrulanamayanlar

- **GND adalarının tamamı:** Dolgu parçalarını tek tek izlemedim. Bağlantı bilgisini `unconnected_items: []` ve görsellerden aldım; TB1.2, TB2.2 ve U2.3 ayrımını iz geometrisinden çıkardım.
- **`parca-gorselleri/`:** BRIF'te geçiyor ama klasörde yok. Soğutucu ölçüsü (bulgu #2), jak/anahtar ölçüleri ve TB1/TB2'nin kablo giriş yönü kontrol edilemedi.
- **BF245B'nin gerçek bacak sırası:** Veri sayfası klasörde yok. README'de montaj uyarısı var (NXP: 1 = D, 2 = S, 3 = G); serigrafi G/S/D yazıyor.
- **TDA2003 Pentawatt pin sırasının fiziksel yönü:** Gövde ile pin dizisinin yerleşimini ayak izinden kontrol ettim; veri sayfasıyla karşılaştırmadım.
- **C11'in kutbu:** İki ucu da LM386'nın kazanç pinlerine (1 ve 8) gidiyor; DC farkı küçük. Kutbun önemini doğrulayamadım.
- **PDF'ler (`sema.pdf`, `ev-baskisi/*.pdf`, SVG'ler):** Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesiyle doğruladım; kaynak şemayla dosya karşılaştırması yapmadım.