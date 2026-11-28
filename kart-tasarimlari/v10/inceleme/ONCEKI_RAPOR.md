# Bağımsız PCB inceleme raporu: kart v9

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` içindeki 50 ağın hepsini `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. LM386 ve TDA2003 pin eşlemesi, elektrolitiklerin kutupları, D1 ve D2 yönleri doğru.
- **Önceki raporun ana bulgusu düzeltilmiş.** Güç katındaki iki GND bağlantısının her biri artık iki paralel kalın telle yapılıyor (T5+T14 ve T8+T16, Ø3,2 / 1,3 mm delik). `secim.json` ve `.kicad_dru` düzeltmeleri de yapılmış.
- **Yeni ve önemli bir sorun var.** Yeni eklenen Ø3,2 mm güç viası pedlerinden üçü, başka ağa ait bakıra 0,52–0,59 mm uzakta. Kullanıcı kuralı en az 0,8 mm.
  - Biri GND ile V12 arasında; köprü olursa besleme kısa devre olur ve sigorta atar.
  - İkisi GND ile hoparlör "+" izi arasında.
  - `drc.json` ise "0 ihlal" diyor. Ölçümlerimle çelişiyor.

**Karar: DÜZELTME GEREK.** Üç viayı birkaç onda bir mm kaydırmak ya da küçültmek yeterli.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v8)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | Güç katı GND akımı tek zil telinde (T12/T14) | **Düzeltildi (asgari çözüm + yedek).** Bakıra alınmadı, ama iki bağlantının her biri artık 2 paralel güç telinden geçiyor. Teller 1,6 mm çizilmiş, delikler Ø3,2 / 1,3 mm:<br>• **A ↔ R:** T5 ve T14. Ada A: U2.3, C2.2, C23.2. Ada R: C7.2, C24.2, TB1.2.<br>• **R ↔ E:** T8 ve T16. Ada E: TB2.2, D2.K.<br>Uçların hangi adada olduğunu dolgu poligonlarından doğruladım. **Ancak yeni bulgu #1 ortaya çıktı.** | `.kicad_pcb` 35189–35242 (teller), 35301 / 35317 / 35405 / 35445 / 35461 / 35469 / 35501 / 35517 (vialar).<br>Ada R: 42116–42245. Ada A: 42732 ve sonrası. Ada E: 41443–41642. |
| 2 | GND ağacı tek tellere dayanıyor | **Kısmen.** Güç katının iki bağlantısı yedekli. Öteki 10 GND bağlantısı hâlâ tek tel: 13 ada, 14 GND teli. | `istatistik.json` 18–186; 13 `filled_polygon` (40694–42732) |
| 3 | C25-Pad1 izi 1,8 mm | **Aynı.** | `.kicad_pcb` 35855, 35879 (genişlik 1.8) |
| 4 | README 32. satır (ortak delik) | **Düzeltildi.** Ama yeni README tutarsızlıkları var (bulgu #4). | `README.md` 32 |
| 5 | `.kicad_dru` J2 kuralı geniş | **Düzeltildi.** Kural artık yalnız R–RN pedleri için. Bu pedlerin arasını 0,39 mm ölçtüm, kuralın alt sınırı olan 0,3 mm'nin üstünde. | `.kicad_dru` 15–17; `PJ-324M.kicad_mod` 89–104 (ped 2,4×3,2, 338,96° döndürülmüş) |
| 6 | Soğutucu kenardan taşıyor | **Aynı.** `parca-gorselleri/` hâlâ klasörde yok. | Glob listesi |
| 7 | `secim.json` eski durumu gösteriyor | **Düzeltildi.** `not` ve `son_kart` (0 / 0 / 0) eklenmiş. | `secim.json` 57–62 |
| 8 | Gürültü (uzun C21-Pad1 ve C25-Pad2 izleri) | **Aynı.** Uzunluklar 114,4 mm ve 102,0 mm. | `ag_iz_genislikleri.tsv` 22, 26 |
| 9 | DIP-8, 3296W ve LED pedleri arası tam 0,8 mm | **Aynı.** | `pedler.tsv` 60–61, 165–175 |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **Üç güç viası bakır boşluk kuralını (≥0,8 mm) ihlal ediyor.** Hesaplar: pedden ize kenar–kenar mesafe; via yarıçapı 1,6 mm, iz yarı genişliği 1,0 mm.<br>• **Via (189,35; 28,5)**, T14'ün batı ucu, GND. V12'nin x=192,469'daki dikey izine uzaklık 192,469 − 1,0 − 189,35 − 1,6 = **0,52 mm**. Köprü olursa 12 V doğrudan GND'ye kısa devre olur.<br>• **Via (194; 62)**, T16, GND. Hoparlör "+" izine (C25-Pad2, 196,5;64,55 → 197,6;60,925) dik mesafe 3,13 mm, yani boşluk **0,53 mm**.<br>• **Via (200; 64)**, T16, GND. Aynı ize dik mesafe 3,19 mm, yani boşluk **0,59 mm**.<br>Dolgu sınırları da bunu doğruluyor: kaplama izlerden 0,8 mm geri çekilmiş, bu vialar ise sınırın 0,2–0,3 mm dışına taşıyor. Örnek: Ada A'nın doğu kenarı x=190,6685, via kenarı x=190,95.<br>Kalın kablo lehimlenecek büyük pedlerde lehim köprüsü riski daha yüksek. Lazer ve asitte de 0,5 mm aralık kuralın altında. | Vialar: `.kicad_pcb` 35517, 35445, 35301.<br>V12 izi: 36167 (x=192,469, y 26,77–30,77).<br>C25-Pad2 izi: 36383.<br>Dolgu kenarları: 42753 (A, x=190,6685), 42182–42184 (R), 41598–41601 (E). | Örnek konumlar; değişiklikten sonra DRC ile doğrulayın:<br>• (189,35; 28,5) → x ≤ 189,05, ya da bu viayı Ø2,6 mm yapın (boşluk 0,82 mm).<br>• (194; 62) → (193,6; 62); hesapladığım boşluk ≈0,92 mm.<br>• (200; 64) → (200,3; 64); hesapladığım boşluk ≈0,88 mm. |
| 2 | **ÖNEMLİ** | **`drc.json` kart dosyasıyla çelişiyor.** 207 kaydın hepsi `silk_*`; clearance ihlali yok, `unconnected_items` boş. Oysa bulgu #1'deki üç ihlal dosya geometrisinden açıkça çıkıyor. Nedenini belirleyemedim. Matkap dosyası 17:31:37'de, DRC 17:31:39'da oluşturulmuş ve `.drl` 1,3 mm via delikleri içeriyor; yani DRC büyük olasılıkla bu vialarla aynı kart üzerinde koştu. | `drc.json` 4, 36–39 (207 kayıt, hepsi `silk`); `ev-baskisi/amfi_yeni.drl` 2, 24 | Düzeltmeden sonra DRC'yi KiCad arayüzünde elle yeniden çalıştırın ve bu üç noktayı görsel olarak kontrol edin. Otomatik DRC çıktısına bu konuda tek başına güvenmeyin. |
| 3 | KÜÇÜK | **Güç vialarının pedleri üst üste biniyor.** (194; 59) ile (194; 62) arası 3,0 mm, ped çapı 3,2 mm. İki tel R tarafında tek bir bakır parçasına lehimleniyor; delikler arasında 1,7 mm malzeme kalıyor. Elektriksel sorun yok, ama "paralel yedek" yalnız tel tarafında geçerli. | `.kicad_pcb` 35445, 35501 | Bulgu #1 düzeltilirken (194; 62)'yi biraz daha aşağı alın (y ≥ 62,3). |
| 4 | KÜÇÜK | **README tutarsızlıkları:**<br>• Satır 15'e göre 32 tel deliğinin hepsi Ø2,6 / 0,9 mm. Gerçekte 8 tanesi Ø3,2 / 1,3 mm.<br>• Satır 42'de "Uçlar geçiş deliği ya da (ortak delikli) ped; aradaki noktalar büküm noktasıdır" yazıyor. Ortak delik ve büküm yok; tablodaki "Büküm noktaları" sütunu da tamamen "—". | `README.md` 15, 42, 44–61; `.kicad_pcb` via listesi | Metni güncelleyin. |
| 5 | KÜÇÜK | **Tel PDF'inde güç telleri etiketli değil.** `06-teller-ustten.pdf`'te tel numarası ya da "GÜÇ TELİ" yazısı yok; güç telleri yalnız biraz kalın çizgiyle ayırt ediliyor. Montajda README tablosuyla eşleştirmek gerekiyor. | `ev-baskisi/06-teller-ustten.pdf` sayfa 1 | Tellerin yanına T numarası ekleyin, güç tellerine "GÜÇ" yazın. |
| 6 | KÜÇÜK | **C25-Pad1 (U2 çıkışı) izi 1,8 mm.** Önceki #3, değişmedi. | `.kicad_pcb` 35855, 35879 | Önceki öneri geçerli. |
| 7 | KÜÇÜK | **Öteki GND bağlantıları tek tel.** Önceki #2'nin kalan kısmı. Örnek: giriş jakı adası tek tele bağlı. | `istatistik.json` | Montajdan sonra multimetreyle kontrol edin. |
| 8 | NOT | **Gürültü ve yerleşim.** Giriş yolu (J1.T → R5 → Q1) x 40–55'te, güç katı x > 155'te; aradaki mesafe iyi. C21-Pad1 (114,4 mm) ve C25-Pad2 (102 mm) uzun. | `pedler.tsv` 65, 139–140, 84–86; `ag_iz_genislikleri.tsv` 22, 26 | Bilgi amaçlı. |
| 9 | NOT | **DIP-8, 3296W ve LED pedleri arası tam 0,8 mm.** Önceki #9, değişmedi. | `pedler.tsv` 60–61, 165–175 | Asitten sonra büyüteçle kontrol edin. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını düğüm düğüm kontrol ettim, hepsi eşleşiyor.
  - GND'de 36 düğüm var, `pedler.tsv`'de de 36 GND pedi. V12'de 8 düğüm.
  - J2.RN boşta (`unconnected-(J2-PadRN)`).
  - MH1–MH5 pedleri ağsız.
- **LM386 (U1):** 1 = R8.1, 2 = GND, 3 = P2 ağı (+IN), 4 = GND, 5 = C14.1 / R9.1, 6 = /V2, 7 = C12.1 (BYPASS), 8 = C11.2. Pinler üstten bakışta saat yönünün tersine diziliyor (1–4 y=81,5'te, 5–8 y=73,88'de).
- **TDA2003 (U2):** 1 = C22.1 (+IN), 2 = R25.1 / R26.1 (−IN), 3 = GND, 4 = C25.1 / R25.2 / R27.1, 5 = /V12.
- **Q1:** Şemada G = 1, S = 2, D = 3; ayak izinde aynı ped numaraları. S pedi (46,46; 68,96) (−2,54; −2,54) kaydırılmış; dizilim üçgen.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'te ped 1 (+) DC olarak yüksek tarafta.
- **Diyotlar:**
  - D1: ped 1 = K = /V12, ped 2 = A = P5.
  - D2: ped 1 = K = GND, ped 2 = A = R3.2.
- **Teller (16 tel):**
  - 32 ucun hepsi aynı ağda bir viaya oturuyor.
  - Hepsi tek düz parça; en uzunu 15,8 mm (≤ 25 mm).
  - Kesişen tel yok.
  - 4 yeni güç telini parça gövdelerine (C2, C24, R27, TB1, C23) ve pedlere karşı ayrıca ölçtüm; üstlerinden geçen yok.
- **Akım ve iz genişliği:**
  - TB1, F1, P4 ve D1-A izleri 3,0 mm.
  - V12 tamamen 2,0 mm ve bakırda.
  - TB2.1 → J2.TN 3,0 mm.
  - Hoparlör "+" izi 2,0 mm.
- **Halka:** Güç vialarında 0,95 mm, öteki vialarda 0,85 mm, J2 R ve RN pedlerinde 0,4 mm.
- **ERC:** 122 kaydın hepsi `lib_symbol_issues`.
- **`.kicad_dru`:** J2 istisnası yalnız R–RN çiftine uygulanıyor.

## 5. Doğrulanamayanlar

- **`drc.json` neden temiz:** DRC'nin bulgu #1'deki üç ihlali neden raporlamadığını belirleyemedim (bulgu #2).
- **Lazer PNG:** Güç vialarının 1000 dpi negatif görüntüde nasıl çıktığını piksel düzeyinde kontrol etmedim.
- **GND adaları:** 13 adanın yalnız 3'ünü (A, R, E) polygon noktalarından izledim. Öteki 10 adanın bağlantısı için `drc.json`'a güvendim; bulgu #2 nedeniyle bu da tam güvenilir değil.
- **Öteki 12 tel:** Gövde ve ped mesafelerini bu turda yeniden ölçmedim. Koordinatlar v8 raporundakilerle aynı.
- **BF245B ve TDA2003'ün fiziksel pin sırası:** Veri sayfası klasörde yok.
- **Soğutucu ve kutu ölçüleri:** `parca-gorselleri/` klasörde yok.
- **`sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız netlist eşleşmesine ve `schematic_parity: []`'ye dayanarak söylüyorum.