# Bağımsız PCB inceleme raporu: kart v8 (185 × 116 mm, yeni tel kuralları)

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` içindeki 50 ağın hepsini `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. LM386 ve TDA2003 pin eşlemesi, elektrolitiklerin kutupları, D1 ve D2 yönleri doğru. DRC'de bakır ihlali, bağlantısız eleman ve şema farkı yok.
- **Yeni tel kuralları sağlanıyor.** 14 telin her biri tek düz parça, en uzunu 15,8 mm. Hiçbiri gövde ya da ped üstünden geçmiyor, birbirini kesmiyor. 28 ucun hepsi kendi ağında bir via.
- **Önceki raporun 4 maddesi düzeltilmiş:** R25 soğutucu alanından çıkmış, hoparlör yolundaki 1,5 mm boğaz kalkmış, T1 teli 49 mm'den 15,8 mm'ye inmiş, ortak delik kalmamış.
- **Önceki ÖNEMLİ bulgu başka tellere taşınmış ama duruyor.** U2'nin GND akımı (T12) ve hoparlör GND dönüşü (T14) hâlâ yalnız zil teliyle taşınıyor. GND kaplaması 13 adadan oluşuyor ve 12 GND teliyle birbirine bağlı; yani her GND teli, iki ada arasındaki tek bağlantı.

**Karar: DÜZELTME GEREK.** Kritik bir elektrik hatası bulmadım. T12 ve T14 için kalın tel kullanılmalı ya da bu iki bağlantı bakıra alınmalı.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v7)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | Güç katı GND dönüşü telde (T6, T13) | **Düzeltilmedi, yeri değişti.** Aynı sorun şimdi T12 ve T14'te. Ayrıntı bulgu #1'de. | `.kicad_pcb` 41395, 42068, 42684 (dolgu adaları) |
| 2 | R25.2 soğutucu alanında | **Düzeltildi.** Soğutucu alanı kartta x 174,62–196,62 aralığına düşüyor (Dwgs.User `(-7.6 -17)–(14.4 -3)`, U2 `(at 182.219 18.978)`). R25.2 (169,16; 14,5) pediyle birlikte x ≤ 170,96'da kalıyor, yani alanın dışında. | `pedler.tsv` 122; ayak izi satır 216–225 |
| 3 | Hoparlör yolunda 1,5 mm boğaz | **Düzeltildi.** Hoparlör yolunda en ince yer artık 1,8 mm (C25-Pad1). C25-Pad2'nin tamamı 2,0 mm, TB2-Pin_1 3,0 mm. | `ag_iz_genislikleri.tsv` 25, 26, 50 |
| 4 | T1 49,3 mm ve bükümlü | **Düzeltildi.** T1 artık 15,8 mm ve tek düz parça. | `istatistik.json` 163–173 |
| 5 | README'de GND tel sayısı | **Düzeltildi.** Tabloda 12 GND teli ve 2 sinyal teli var, toplam 14; istatistikle aynı. Ancak yeni bir README tutarsızlığı var (bulgu #4). | `README.md` 44–59 |
| 6 | Ortak deliklerde pay dar | **Konu kalmadı.** 28 tel ucunun hepsi via (Ø2,6 / 0,9 mm). Parça pedi paylaşan tel ucu yok. | `.kicad_pcb` 35285–35476, 36927–36942, 37791–37806 |
| 7 | `secim.json` son kartı yansıtmıyor | **Aynı.** Hâlâ `"baglantisiz": 1` ve `basarisiz: ['Net-(C25-Pad2)']` yazıyor; `drc.json` ise `unconnected_items: []`. | `secim.json` 8, 28; `drc.json` 38 |
| 8 | Giriş katı ile güç katı arası mesafe | **Aynı ve iyi.** Giriş katı x≈40–55'te, güç katı x>155'te. | `pedler.tsv` |
| 9 | D2 ve Q1'de bakırda kutup işareti yok | **Kısmen düzeldi.** D2 serigrafisinde artık K ve A harfleri var. Bakırda iki ped hâlâ aynı oval şekilde. | LED ayak izi satır 89–110 |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **Güç katının GND akımı iki zil telinden geçiyor.** GND kaplaması 13 dolgu adası, aralarında 12 GND teli var ve DRC'ye göre hepsi bağlı. Bu durumda her GND teli iki ada arasındaki tek bağlantıdır. Güç katında üç ada var:<br>• **Ada A:** U2.3 ve C2.2. V12'nin x=192,47'deki dikey izinin batısında kalıyor.<br>• **Ada R:** TB1.2 (adaptör GND), C7.2 (1000 µF) ve C24.2.<br>• **Ada E:** TB2.2 (hoparlör −) ve D2.K. C25-Pad2'nin çapraz izi bu adayı R'den ayırıyor.<br>A ile R arasındaki tek bağlantı **T12** (6,7 mm), R ile E arasındaki tek bağlantı **T14** (6,3 mm). Hoparlör akımının tamamı ve U2'nin besleme dönüşü bu iki telden geçiyor; teller kartta 1,0 mm çizilmiş. Tel koparsa ya da soğuk lehim olursa ya hoparlör sessiz kalır ya da U2'nin GND'si C7'den kopar; bu da osilasyon ve uğultu riski demek. README bu iki teli öteki GND telleri gibi yalnız "ZORUNLU" diye işaretlemiş. | Ada E: `.kicad_pcb` 41395–41594 (sağ kenar; TB2.1 kesintisi 41475–41479; C25-Pad2 kenarı 41545–41554).<br>Ada R: 42068–42196 (TB1.1 kesintisi 42145–42155; x=194,27 dikey kenarı 42195).<br>Ada A: 42684 ve sonrası (U2.5 yayı 42697–42702; x=190,67 kenarı 42705).<br>Vialar: T12 35470/35382, T14 35422/35286.<br>V12 izi: 36047, 36183, 35855, 36119, 35919.<br>C25-Pad2 izi: 36303–36435. | **Tercih edilen:** U2.3 ile C7.2 arasını bakırla bağlayın. Örneğin V12 dikey izini C2.1'in doğusundan dolaştırın. C25-Pad2 izini TB1.2–TB2.2 hattını kesmeyecek şekilde, x>205 tarafından ya da TB2'nin altından J2'ye indirin.<br>**Asgari çözüm:** T12 ve T14'ü ≥0,5 mm² kabloyla yapın; README'de ve tel PDF'inde (`06-teller-ustten`) "GÜÇ TELİ" diye işaretleyin. |
| 2 | KÜÇÜK | **GND bağlantısı tamamen tek tellere dayanıyor.** 13 ada ve 12 tel bir ağaç oluşturuyor; yedek bağlantı yok. Herhangi bir GND teli koparsa bir ada GND'den kopar. Örnek: T6 kopar ya da lehimi tutmazsa J1.S, RV4 ve JP1.2'nin bulunduğu ada (giriş jakı şasesi) GND'siz kalır. | `.kicad_pcb` 40646–40755 (ilk ada) ve filled_polygon sayısı 13; `istatistik.json` (12 GND teli); `drc.json` 38 | Montajdan sonra her GND telinin iki ucu arasını multimetrede kontrol edin. Mümkünse giriş adasına ikinci bir tel ekleyin. |
| 3 | KÜÇÜK | **C25-Pad1 (U2 çıkışı) izi 1,8 mm ve sıkışık.** y=12,028'deki parça kart kenarına 1,13 mm, U2.2 pedine (U2−) yaklaşık 0,85 mm uzakta. Kural sağlanıyor ama hem "tercihen ≥2 mm" altında hem de çıkışla ters giriş arasında. Asitte alttan yenme payı az. | `.kicad_pcb` 35807–35836; U2.2 (183,92; 15,28), ped 2,4×3,0 | Mümkünse izi 2 mm yapın ya da U2'yi 0,5 mm aşağı kaydırın. |
| 4 | KÜÇÜK | **README tutarsızlığı.** 32. satırda "bazı tel uçları parça pedinin deliğini paylaşıyor… Listesi aşağıda" yazıyor. v8'de böyle bir tel ucu yok ve liste de verilmemiş. Bu yüzden `lib_footprint_mismatch` kontrolünün yok sayılması artık gerekçesiz. | `README.md` 32; `drc.json` 26–29; via listesi | Satırı silin ya da gerekçeyi güncelleyin. |
| 5 | KÜÇÜK | **`.kicad_dru` "J2 RN bosta pin" kuralı gereğinden geniş.** Kural, J2'nin bütün ped çiftlerinde boşluk alt sınırını 0,3 mm'ye indiriyor; istisna yalnız R–RN için gerekli. Ölçtüğüm öteki J2 çiftleri (T–TN, S–TN, R–T) şu an zaten ≥2,8 mm aralıklı, yani pratikte zarar yok. | `amfi_yeni.kicad_dru` 15–17 | Koşulu R ve RN pedleriyle sınırlayın (`A.Pad`/`B.Pad` adları). |
| 6 | NOT | **Soğutucu kart kenarından ~8 mm dışarı taşıyor ve U2 gövdesi kenara yaklaşık 0,78 mm uzakta.** Soğutucu alanı y 1,98–15,98, kart üst kenarı y=10. U2 gövdesi (F.Fab) y=10,78'de başlıyor. Arka panel ya da kutu açısından kontrol edilmeli. README de kutuya sığmanın doğrulanması gerektiğini yazıyor. | Ayak izi satır 216–225 ve 537–547; Edge.Cuts `(30 10)–(215 126)` (`.kicad_pcb` 35064–35074) | Gerçek soğutucu ölçüsü ve kutu ile karşılaştırın. |
| 7 | NOT | **`secim.json` hâlâ eski deneme durumunu gösteriyor** (1 bağlantısız, C25-Pad2 başarısız). Son DRC temiz. | `secim.json` 8, 28 | Yalnız bilgi amaçlı. |
| 8 | NOT | **Gürültü ve yerleşim.** Giriş yolu (J1.T → R5 → Q1) x 40–55'te ve güç katından uzak; bu iyi. Ancak TDA2003 giriş ağı (C21-Pad1) 114,4 mm uzunluğunda ve kartı çapraz geçiyor. Hoparlör "+" izi (C25-Pad2) de 102 mm. | `ag_iz_genislikleri.tsv` 22, 26 | Uğultu ya da osilasyon olursa önce bulgu #1'e bakın. |
| 9 | NOT | **DIP-8, 3296W ve LED pedleri arası tam 0,8 mm** (ped 1,74 mm, aralık 2,54 mm). Kural sınırında; lazerle yakma ve asitte köprü riski en yüksek yer burası. | `pedler.tsv` 165–175, 60–61 | Asitten sonra U1, TR1 ve D2 çevresini büyüteçle kontrol edin. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamı eşleşiyor.
  - GND ağında 36 düğüm var; `pedler.tsv`'de de 36 GND pedi.
  - J2.RN boşta (`unconnected-(J2-PadRN)`).
  - İstenen parçaları tümüyle kontrol ettim: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1.
- **LM386 (U1):**
  - Pinler: 1 = R8.1, 2 = GND, 3 = P2/R7.1/RV1.2, 4 = GND, 5 = C14.1/R9.1, 6 = /V2, 7 = C12.1, 8 = C11.2.
  - Dizilim saat yönünün tersine: 1–4 y=81,5'te x artarak, 5–8 y=73,88'de x azalarak.
- **TDA2003 (U2):** 1 = C22.1 (+IN), 2 = R25.1/R26.1 (−IN), 3 = GND, 4 = C25.1/R25.2/R27.1, 5 = /V12.
- **Q1:**
  - Şemada 1 = G, 2 = S, 3 = D; ayak izinde aynı ped numaraları.
  - Ped 2 (S), (2,54; −2,54) kaydırılmış; üçgen dizilim brifle uyumlu.
- **Elektrolitikler:**
  - C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'te ped 1 (+) DC olarak yüksek tarafta.
  - Ø5 kapasitörlerin ayak izinde bacak aralığı 3,5 mm, gövde iki pedin ortasında.
- **Diyotlar:**
  - D1: ped 1 = K = /V12, ped 2 = A = P5.
  - D2: ped 1 = K = GND (solda, serigrafide "K"), ped 2 = A = R3.2.
- **Besleme yolu:** TB1.1 → F1.1, F1.2 → P4 ve P5 → D1.A izleri 3,0 mm. V12'nin tamamı 2,0 mm ve telsiz.
- **Hoparlör yolu:** Bakırda telsiz. En ince yer 1,8 mm; TB2.1 → J2.TN 3,0 mm.
- **Teller (14 tel):**
  - Uçlar: 28 via'nın her biri bağlı olduğu telle aynı ağda.
  - Kesişme: Kesişen tel yok.
  - Gövde ve ped mesafelerini elle hesapladım:
    - T3: C14 gövdesine 1,5 mm.
    - T5: R12.2 pedine 1,28 mm, R18.1 pedine 0,92 mm.
    - T8: TR1 gövdesine 2,3 mm.
    - T6: via, J1 gövdesine 1,7 mm.
    - T14: TB1 gövdesinin dışında.
    - T12: C23 ve C2 gövdelerinin dışında.
    - T1 ve T2: R20 gövdesinin ve pot gövdelerinin (y ≥ 116,5) dışında.
  - Sonuç: Hiçbir tel gövde ya da ped üstünden geçmiyor.
- **Halka:** En küçük halka 0,47 mm (DIP, TR1 ve LED). Via'larda 0,85 mm.
- **Kenar boşlukları:**
  - Kaplama poligonu 31–214 / 11–125, yani kenara 1 mm; `min_thickness 1.5`.
  - Kenar istisnası yalnız J2.S'de (≈0,2 mm).
- **DRC ve ERC:**
  - DRC'deki 207 kaydın hepsi `silk_*`. `unconnected_items` ve `schematic_parity` boş.
  - ERC'deki 122 kaydın hiçbiri `li…` ile başlamayan bir türde değil; yani hepsi kütüphane sembolü uyarısı.
- **Ön panel sırası (x değerleri):** J1 (≈42) → RV4 (64) → RV1 (86) → SW1 kablo pedleri → RV2 (129) → RV3 (153) → J2 (≈175) → D2 (190).
- **Lazer PNG:**
  - Aynalı: MH5 solda görünüyor, yazı ters okunuyor.
  - Negatif: siyah = bakırsız alan.
  - Kart ölçüsü görüntüde yaklaşık 185 × 116 mm; 50 mm cetvel ≈49,8 mm ölçülüyor.
  - Sayfa A4, 1000 dpi (11693×8269 piksel).

## 5. Doğrulanamayanlar

- **Öteki 10 GND adasının sınırları:** Tek tek izlemedim. Bulgu #1'deki üç adayı polygon noktalarından ve iz geometrisinden çıkardım; C1.2'nin hangi adada olduğunu belirlemedim.
- **`parca-gorselleri/`:** BRIF'te geçiyor ama klasörde yok. Soğutucu, jak, anahtar ölçüleri ve kutuya sığma kontrol edilemedi.
- **BF245B'nin gerçek bacak sırası** ve **TDA2003'ün fiziksel pin yönü:** Veri sayfası klasörde yok.
- **PDF ve SVG dosyaları** (`sema.pdf`, `ev-baskisi/*.pdf`): Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesiyle doğruladım.
- **Akım kapasitesi:** Bakır kalınlığı bilinmediği için 2 mm V12 izinin ısınmasını hesaplamadım.