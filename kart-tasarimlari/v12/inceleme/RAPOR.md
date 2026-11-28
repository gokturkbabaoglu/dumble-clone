# Bağımsız PCB inceleme raporu: kart v12

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` dosyasındaki (5313–6478) 50 ağın her düğümünü `pedler.tsv` ile tek tek karşılaştırdım; sapma yok. GND ağında 36 düğüm var, kartta da 36 GND pedi var. LM386, TDA2003, Q1, elektrolitikler, D1 ve D2'nin pinleri ve kutupları doğru.
- **v11'in asıl bulgusu düzeltilmiş.** T17 teli ve iki viası, (194; 62) ile (200; 64), hem `.kicad_pcb` dosyasından hem `.drl` dosyasından kalkmış. 16 tel arasında kesişen yok. Bir telin başka bir telin viasının üstünden geçtiği yer de yok.
- **Teller gövdelerin üstünden geçmiyor.** Kartta 79 parçanın her biri için F.Cu "govde_*" yasak alanı var (`.kicad_pcb` 38192–40826). DRC'de 0 ihlal var. Elle yaptığım ölçümler de bunu doğruluyor.
- **Kalan sorunlar küçük.** Tel etiketlerinin üçü yanlış yerde ya da yanlış tele daha yakın (T1, T4, T6). C25-Pad1 izinin bir bölümü 1,8 mm. 10 ince GND teli yedeksiz.

**Karar: GEÇTİ.** Kullanıcı kuralı ihlali ya da elektriksel hata bulmadım. Baskıdan önce #1–#2 etiket düzeltmelerini yapmanızı öneririm.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v11)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | T5 ile T17 kesişiyordu; T5, T17'nin deliğinin üstünden geçiyordu | **Düzeltildi** | • F.Cu'da yalnız 16 iz kalmış (`.kicad_pcb` 35350–35459, 37120, 37984).<br>• 32 via var; aralarında (194; 62) ve (200; 64) yok (35462–35683, 37128–38005).<br>• `.drl` 214–221'de yalnız 8 güç viası var.<br>• Tüm tel çiftlerini elle kontrol ettim, kesişme yok. |
| 2 | Tel etiketleri üst üste biniyordu | **Kısmen** | • "T5 GÜÇ" artık (197,02; 65,05) noktasında; C24 pedinden uzak (35236).<br>• "T6 GÜÇ" artık T4 etiketinin üstünde değil, ama kendi telinden uzağa taşınmış (yeni bulgu #2).<br>• "T4 GÜÇ" yerinde kalmış ve T6 teline daha yakın (bulgu #2).<br>• Yeni sorun: "T1" etiketi T2'nin viasına bitişik (bulgu #1). |
| 3 | Silinen viadan GND damla poligonu kalmıştı | **Düzeltildi** | `.kicad_pcb` içinde x 185–189, y 27–29 aralığında `gr_poly` noktası yok (Grep sonucu boş). |
| 4 | C25-Pad1 izinin bir bölümü 1,8 mm | **Aynı** | `ag_iz_genislikleri.tsv` 25: en ince 1,80 mm |
| 5 | 10 ince GND teli yedeksiz | **Aynı** | T2, T3, T7, T8, T10–T14, T16: 1,0 mm (`istatistik.json`) |
| 6 | 0,83 / 0,89 mm boşluklar | **Düzeltildi** | O boşluklar T17 vialarıyla birlikte ortadan kalktı. DIP-8, TR1 ve LED pedleri arasındaki 0,80 mm aynı. |
| 7 | README'de yok sayılan DRC kontrollerinin gerekçesi yoktu | **Düzeltildi** | README 34. Yalnız `tuning_profile_track_geometries` açıklanmamış (`drc.json` 15); bu kart için önemsiz. |
| 8 | Gürültü / yerleşim (NOT) | **Aynı** | Aşağıda #6 |
| — | Soğutucu kenardan taşıyor olabilir | **Doğrulanamadı** | `parca-gorselleri/` klasörü yine yok (Glob listesinde görünmüyor) |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | KÜÇÜK | **"T1" etiketi T2'nin ucunda duruyor.**<br>• T1 teli y = 111,55'te. "T1" etiketi (142,52; 116,06) noktasında, yani T1'in 4,5 mm güneyinde. Arada T2 teli var.<br>• Etiket T2'nin doğu viasına değiyor: via (141,28; 114,28), Ø2,6.<br>• Tel PDF'ini okuyan biri "T1"i GND teli T2 sanabilir. T1 ise sinyal ağı Net-(RV2-Pad2). | `.kicad_pcb` 35180–35181 (etiket), 35366–35371 (T2), 37120–37125 (T1); `06-teller-ustten.pdf` | Etiketi T1'in kuzeyine, örneğin ≈(142,5; 109,8) noktasına taşıyın. R20 gövdesinin (y ≤ 109,25) altında kalmasına dikkat edin. |
| 2 | KÜÇÜK | **T4 ve T6 etiketleri yanlış tele yakın.**<br>• "T4 GÜÇ" (193,40; 29,18): x = 193,4'te T4'ün ekseni y ≈ 25,7, T6'nınki y ≈ 31,8. Etiket T6'ya daha yakın.<br>• "T6 GÜÇ" (191,85; 39,22): T6'nın 7 mm güneyinde, C2 ile C7 gövdelerinin arasında. Tel ile etiketin arasında C2 duruyor.<br>• İki tel de GND olduğu için yanlış eşleme elektriksel hata doğurmaz. Ama montaj listesiyle karşılaştırmayı zorlaştırır. | `.kicad_pcb` 35202–35214, 35374–35395; govde_C2 / govde_C7 (39736, 38682) | T4 etiketini ≈(196; 24) noktasına, T6 etiketini ≈(192; 30) noktasına taşıyın. |
| 3 | KÜÇÜK | **C25-Pad1 izinin bir bölümü hâlâ 1,8 mm.** Bu iz U2 çıkışını taşıyor. Kural ≥ 1,5 mm olduğu için karşılanıyor; tercih edilen ≥ 2 mm'nin altında. | `ag_iz_genislikleri.tsv` 25 | Yer varsa 2 mm'ye çıkarın. |
| 4 | KÜÇÜK | **12 tel GND adalarını birleştirmek için var; 10'u tek, ince (1,0 mm) ve yedeksiz.** GND kaplaması çok parçalı. Kopuk bir tel bir adayı sessizce boşta bırakır. DRC bunu fark edemez, çünkü teller kartta "bağlı" görünür. | `istatistik.json` 19–211; README 47–62 | Montajdan sonra her telin iki ucunu multimetreyle ölçün. Bu, README'de de yazıyor. |
| 5 | NOT | **Bazı ped boşlukları tam sınırda: 0,80 mm.**<br>• DIP-8 / TR1 / LED: 2,54 mm aralık, 1,74 mm ped.<br>• Küçük elektrolitikler ve C23: 3,5 mm aralık, 2,7 mm ped.<br>Lazer ve asitle üretimde köprü riski en çok bu noktalarda. | `pedler.tsv` 6–9, 32–33, 60–61, 165–175 | Asitten sonra bu noktaları büyüteçle kontrol edin. |
| 6 | NOT | **Gürültü / yerleşim.**<br>• Giriş yolu x < 61'de: J1.T (40,75; 103,5) → R5 (42,5 → 52,66; 87,5) → Q1 (46–49; 66–71,5).<br>• Güç katı, besleme ve hoparlör yolu x > 155'te. Aralarındaki mesafe iyi.<br>• Uzun izler var: C21-Pad1 114,4 mm, C25-Pad2 102 mm. | `pedler.tsv` 65, 84–86, 139–140; `ag_iz_genislikleri.tsv` 22, 26 | Bilgi amaçlı. |
| 7 | NOT | **/V12 her yerde 2,0 mm.** README 24 besleme için 3,0 mm hedeflendiğini söylüyor. Kural (≥ 1,5 mm) karşılanıyor ve 2 A için 2 mm yeterli. TB1 → F1 → P4 ve D1-A 3,0 mm. | `ag_iz_genislikleri.tsv` 2, 28, 37, 49 | İsteğe bağlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağı düğüm düğüm kontrol ettim; hepsi eşleşiyor.
  - Brifte tamamı istenen U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1'in bütün pedleri doğru ağda.
  - J2.RN boşta (`unconnected-(J2-PadRN)`); MH1–MH5 ağsız.
- **U1 (LM386):**
  - Pin–ağ: 1 = Net-(R8-Pad1), 2 = GND, 3 = Net-(P2) (+IN), 4 = GND, 5 = Net-(C14-Pad1) (OUT), 6 = /V2, 7 = BYPASS (C12.1), 8 = Net-(C11-Pad2).
  - Fiziksel dizilim: pin 1 (79,5; 81,5) yuvarlatılmış dikdörtgen; üstten bakışta saat yönünün tersine sıralı.
- **U2 (TDA2003):** 1 = C22.1 (+IN), 2 = R25.1 / R26.1 (−IN), 3 = GND, 4 = C25.1 / R25.2 / R27.1 (OUT), 5 = /V12.
- **Q1:** pin 1 = G (49; 71,5), pin 2 = S (46,46; 68,96, geriye bükülü), pin 3 = D (49; 66,42). Netlist'teki Q_NJFET_GSD sırasıyla aynı. Pedler arası boşluk 1,09 mm.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'te ped 1 (+, yuvarlatılmış dikdörtgen) DC olarak yüksek tarafta.
- **Diyotlar:**
  - D1: ped 1 = K = /V12, ped 2 = A = P5.
  - D2: ped 1 = K = GND, ped 2 = A = R3.2. Ayak izi açıklamasında "1 = K, solda" yazıyor.
- **Teller:**
  - 16 tel, 32 via. Her telin iki ucu aynı ağdaki bir viaya oturuyor.
  - Uzunluklar `istatistik.json` ve README ile tutarlı: toplam 161,8 mm, en uzunu 15,8 mm.
  - Kesişen tel yok.
  - En yakın tel–tel noktası: T1'in viası ile T2 arası ≈ 0,81 mm. En yakın tel–gövde noktası: T5'in viası ile TB1 yasak alanı arası 0,35 mm, fab çizgisi arası 0,7 mm.
- **Halka:** En küçükleri J2 R/RN 0,4 mm, DIP / TR1 / LED 0,47 mm, vialar 0,85 ve 0,95 mm. Hepsi ≥ 0,35 mm.
- **Kenar:** GND dolgu çerçevesi (31; 11)–(214; 125), kart kenarı (30; 10)–(215; 126). Yani dolgu kenardan 1 mm içeride.
- **DRC:** 207 kaydın hepsi serigrafi uyarısı (199 `silk_over_copper` + 8 `silk_edge_clearance`). `unconnected_items: []`, `schematic_parity: []`.
- **ERC:** 245 satırlık kaydın hepsi `lib_symbol_issues` (122 kayıt).
- **Kural dosyası (.kicad_dru):** Genel boşluk 0,8, kenar 1,0, B.Cu iz ≥ 1,5, halka 0,35. İstisnalar yalnız J1/J2 ve J2-RN için; brifle uyumlu.
- **Ön panel sırası:** J1 (x 42) < RV4 (64) < RV1 (86) < [SW1 kablo pedleri] < RV2 (129) < RV3 (153) < J2 (175) < D2 (190). Güç anahtarı P4/P5 kablo pedli.
- **Lazer dosyası (`01-…pdf`):** aynalı (yazı ters), negatif, 50 mm cetvelli.
- **.drl ve DRC aynı kart üzerinde:** `.drl` 20:10:48'de, DRC 20:10:50'de üretilmiş.

## 5. Doğrulanamayanlar

- **GND ada topolojisi:** 13 dolgu poligonunu tek tek izlemedim. Güç dönüş yolunun (TB1.2 → T5 → doğu adası → T4 / T6 → U2.3 ve TB2.2 → T9) tamamen kalın tellerden ve geniş dolgudan geçtiğini kesin söyleyemiyorum. Bağlantının olduğu `unconnected_items: []` kaydına dayanıyor; dönüş akımının hangi yoldan aktığını görselden kesin çıkaramadım.
- **Klemens kablo giriş yönü:** TB1 ve TB2'de kablonun hangi yandan girdiğini ayak izinden kesin çıkaramadım. Fab çizgilerine bakınca (y = +2,6 / +4,1) giriş güneye bakıyor olabilir. Öyleyse:
  - Hoparlör kablosu T9'un batı viasının (190,5; 114,5) ve D2'nin üstünden geçer.
  - DC kablosu F1 yuvasına doğru uzanır.
  Bu yüzden montaj öncesi parçayla deneyin.
- **Soğutucu ve kutu ölçüleri:** `parca-gorselleri/` klasörü pakette yok.
- **Veri sayfaları:** BF245B ve TDA2003'ün fiziksel bacak sırasını doğrulayamadım. README 37'deki BF245 uyarısı geçerli.
- **KiCad DRC:** Kendim çalıştıramadım. `drc.json`'a ve elle ölçtüğüm noktalara dayanıyorum.
- **Lazer PNG:** 1000 dpi görüntüyü piksel düzeyinde incelemedim.
- **`sema.pdf`:** Açmadım. Şemanın değişmediğini netlist eşleşmesine ve `schematic_parity: []` kaydına dayanarak söylüyorum.