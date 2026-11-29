# Bağımsız PCB inceleme raporu: kart v12-final (inceleme düzeltmeleri sonrası)

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` dosyasındaki 50 ağın her düğümünü `pedler.tsv` ile tek tek karşılaştırdım; sapma yok. DRC'de yalnız 207 serigrafi uyarısı var, `unconnected_items` ve `schematic_parity` boş. ERC'de 122 kayıt var, hepsi `lib_symbol_issues` uyarısı. Kartta 17 tel var: hepsi yatay ya da dikey, en uzunu 21 mm, birbirini kesen yok.
- **Önceki raporun 1. bulgusu (hoparlör GND'si) düzeldi.** TB2.2'nin ped cebi artık doğuya ≈6 mm genişlikte açılıyor. Hoparlör dönüşü T7 ve T15 GÜÇ telleriyle TB1.2/C7 adasına, oradan da T6 GÜÇ teliyle U2.3'e ulaşıyor. Ancak **D2.2'nin altındaki 1,40 mm şerit hâlâ kartta**. Artık tek yol değil, ama "1,5 mm altında bakır yok" kuralını çiğniyor; README de aksini söylüyor.
- **Önceki 2. bulgu (oval ped girişleri) kısmen düzeldi.** U1.1, U1.8 ve D2.2'de iz pede artık uzun ucundan giriyor. **U1.5'te ise C14 izinin dikey parçası pedin uzun kenarına yandan biniyor**; alttan giren kısa parça bu durumu ortadan kaldırmıyor.

**Karar: DÜZELTME GEREK.** Kart elektriksel olarak doğru. Kalan iki sorun (#1, #2) kullanıcı kuralı ihlali; elektriksel riskleri düşük ve düzeltmeleri küçük.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | TB2.2 dönüşü 1,40 mm boğazdan geçiyordu | **Düzeldi, ama 1,40 mm şerit duruyor** | • D2-A izinin dikey kısmı T8 zil teli oldu: `.kicad_pcb` 35233–35254.<br>• TB2.2 cebi doğuya açık: T8 deliklerinin boşluk halkaları arasında y 106,85 → 112,92 (39553–39601).<br>• Ada 5 içinde T7 (201; 64) ve T15 (202; 60) var (33430–33443).<br>• D2.2 altında şerit hâlâ var (bulgu #1). |
| 2 | U1.1, U1.5, U1.8 ve D2.2 girişleri | **Kısmen düzeldi** | • U1.1: 35298–35311, iz y 83,1'de bitiyor.<br>• U1.8: 35441–35463, iz y 72,28'de bitiyor.<br>• D2.2: 35257–35294, iz y 119,4'te bitiyor.<br>• U1.5: yan temas sürüyor (bulgu #2). |
| 3 | Etiket yanlış tele daha yakın | **Düzelmedi** (etiketin adı değişti) | Teller yeniden numaralanmış; aynı etiket artık "T14" adını taşıyor ve T3'e daha yakın (bulgu #3). |
| 4 | README'de olmayan "U2.3 saplaması" | **Düzeldi** | README 28: "ayrı saplama izi yok". |
| 5 | Geri besleme kolu 2,0 mm | Değerlendirme aynı | Bulgu #7 |
| 6 | Gürültü / R6 uzakta | **Aynı** | R6 hâlâ (46,5; 28,5); Q1-G 64,1 mm (`ag_iz_genislikleri.tsv` 41). |
| 7 | U1.7 izi DIP satırları arasından geçiyor | **Aynı** | 34798–34812: y 77,48, U1.8'e 0,80 mm. |
| 8 | J2.S GND'ye bağlı değil | **Aynı** (şemadan geliyor) | `netlist.net` 6086–6105 |
| — | Soğutucu ölçüsü | **Doğrulanamadı** | `parca-gorselleri/` klasörü pakette yine yok (Glob listesi). |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **D2.2 altında 1,40 mm GND şeridi duruyor.**<br>• D2.2'nin boşluk halkasının alt ucu y = 123,60'ta, dolgunun alt sınırı y = 125'te; aradaki bakır 1,40 mm.<br>• Bu, kullanıcının "1,5 mm altında bakır YOK (GND kaplamasının en dar şeridi dahil)" kuralını çiğniyor.<br>• README 28'deki "kartta 1,5 mm altında bakır yok" ifadesi yanlış.<br>• Artık tek yol olmadığı için kopması TB2.2'yi boşta bırakmaz. | • `.kicad_pcb` 39530–39535: D2.2 halkası, alt nokta y = 123,6005.<br>• 39512–39513: dolgu alt kenarı y = 125.<br>• 38421: `min_thickness 1.5` var ama şerit dolguda kalmış. | • Kaplama sınırını D2 bölgesinde y ≈ 123'e çekin, ya da D2 altına bir kural alanı (keepout) koyun.<br>• Dolguyu yeniden doldurup DRC'yi tekrar çalıştırın. |
| 2 | **ÖNEMLİ** | **U1.5'te C14 izi pedin uzun kenarına yandan biniyor.**<br>• C14.1'den inen 2,0 mm iz x = 88,5'te y 61,5 → 73,88 arasında uzanıyor; bakırı x 87,5–89,5.<br>• U1.5 pedi x 86,32–87,92 aralığında.<br>• Sonuç: iz, pedin doğu kenarıyla y ≈ 72,3–74,9 boyunca 0,42 mm üst üste biniyor. Kavşak noktası (88,5; 73,88) pedin yanında.<br>• Alttan giren kısa parça ((87,12; 76,48) → 75,48) kuralın şeklini sağlıyor, ama iz yine de pede yandan değiyor.<br>• Aynı ağ olduğu için DRC bunu görmez. README 5'teki "U1.5 düzeltildi (ovalkontrol.py)" ifadesi yalnız iz uçlarını denetlemiş görünüyor (bu bir tahmin). | • `.kicad_pcb` 35641–35672: dört C14-Pad1 parçası.<br>• `pedler.tsv` 172: U1.5 (87,12; 73,88), ped 1,6 × 3,6. | • Dikey izi x ≥ 89,7'ye kaydırın (ped kenarı 87,92 + 0,8 boşluk + 1,0 yarım iz).<br>• Kavşağı y ≈ 77,5'e, satır arasına indirip pede yalnız alttan girin.<br>• Ya da C14 → R9 → U1.5 bağlantısını tümüyle alt uçtan yapın. |
| 3 | KÜÇÜK | **"T14" etiketi T3'e daha yakın** (önceki #3'ün aynısı). Etiket (193; 24,8). T3 GÜÇ teli y = 23'te (1,8 mm uzakta), T14 teli y = 27'de (2,2 mm). Montajcı kalın T3 kablosunun yerine ince teli takabilir. | • 33295–33297: etiket.<br>• 33406–33419: iki tel. | Etiketi T14'ün güneyine, ≈(193; 29) civarına taşıyın. "T6 GÜÇ" etiketi (191; 29,8) ile çakışmamasına dikkat edin. |
| 4 | KÜÇÜK | **Ana elektrolitik C1'in (2200 µF, /V12) GND'si yalnız bir ince tele bağlı.**<br>• C1.2, kendi küçük dolgu adasında (x 133–155, y 36–62). Bu adada başka GND pedi yok.<br>• Adanın tek çıkışı T11 zil teli: 1,0 mm, delik 0,9; R17.2 (U2.3 adası) ile bağlantı.<br>• Brifteki "ana GND dönüşü" listesinde C1 yok, ama C1'in dalgalanma akımı bu telden geçiyor ve tek lehim noktası koparsa C1 boşta kalır.<br>• README T11'i GÜÇ teli değil "ZORUNLU" olarak işaretlemiş. | • `.kicad_pcb` 40186–40246: C1 adası.<br>• 33390–33395: T11 teli.<br>• 33718–33787: C1.2 → (143,5; 40) izi.<br>• README 62 | T11'i GÜÇ teli yapın (Ø3,2 / 1,3 mm delik, ≥ 0,5 mm² kablo) ya da yanına ikinci bir tel ekleyin. |
| 5 | KÜÇÜK | **Net-(J2-PadS) 2,5 mm.** Kural "geri kalan her şey 2,0 mm" diyor; bu ağ README 24'teki 2,5 mm listesinde de yok. Zararı yok (J2.S pedi 3,0 mm > 2,5), ama kural ve belgeyle tutarsız. | • `ag_iz_genislikleri.tsv` 34<br>• `.kicad_pcb` 35577–35598 | Ya 2,0 mm'ye indirin ya da README'ye istisna olarak yazın (kulaklık dönüş yolu). |
| 6 | NOT | **T3 GÜÇ teli bir darboğaza bağlanıyor.**<br>• T3'ün doğu ucu (204; 23), U2 çıkış izinin kuzeydoğusundaki köşe bölgede.<br>• Bu bölge hoparlör adasına (ada 5) yalnız C25.1 yanındaki 1,8 mm kenar şeridiyle (x 212,2 → 214) bağlı.<br>• Kural ihlali yok (1,8 ≥ 1,5) ve asıl yol (T6, T7, T15) kalın. Ama T3'ün "güç katı GND akımını taşır" notu abartılı. | • 39645–39653: x 211,55 / 212,2 sınırları.<br>• 33406–33411: T3 teli. | Bilgi amaçlı. İsterseniz README notunu "yedek yol" diye düzeltin. |
| 7 | NOT | **TDA2003 geri besleme kolu 2,0 mm. İstisnayı uygun buluyorum.**<br>• Yol: U2.4 → y 11,6 → x 169,16 → R25.2.<br>• R25 = 220 Ω; tepe akım ≈ 6 V / 222 Ω ≈ 27 mA. 2,0 mm fazlasıyla yeter.<br>• İz kart kenarından 1,12 mm, U2.2'den 0,98 mm uzakta.<br>• C25-Pad1'in geri kalanı 2,5 mm: 53,7 + 24,7 = 78,4 mm, tablodaki toplamla tutarlı. | 34846–34871, 34838–34902 | — |
| 8 | NOT | **Gürültü / yerleşim.**<br>• Giriş zinciri x < 61'de: J1.T (40,75; 103,5) → R5 → Q1 (49; 71,5). Güç katı x > 140'ta. Aradaki mesafe iyi.<br>• Q1-G 64,1 mm uzun, çünkü R6 (1 MΩ) (46,5; 28,5)'te.<br>• Ayrıca C1'in dönüşü (#4) U2.3 adasına R17.2 noktasından giriyor. R17 ton yığınının, R24 ise TDA girişinin GND'si; ikisi de aynı adada. | • `pedler.tsv` 84, 139–142, 104, 120<br>• `ag_iz_genislikleri.tsv` 41 | İleride R6'yı Q1'in yanına alın. #4 düzeltilirse C1 telini doğrudan U2.3/C7 bölgesine götürün. |
| 9 | NOT | **U1.7 (BYPASS) izi DIP satırlarının arasından geçiyor** (y 77,48). U1.8'e 0,80 mm, U1.1'e 1,22 mm uzakta. Komşu pinlerin arasından geçmediği için yasağa girmiyor, ama kartın en dar noktalarından biri. | 34798–34812 | Asitten sonra büyüteçle kontrol edin. |
| 10 | NOT | **Kural dosyasında jak pedleri için kenar alt sınırı 0,1 mm** ("On panel jaklari kenar"). Brifte istisna 0,2 mm olarak geçiyor. Gerçek değer 0,2 mm: J2.S pedinin alt kenarı 125,8, kart kenarı 126. | • `amfi_yeni.kicad_dru` 15–17<br>• `pedler.tsv` 69 | Kural dosyasını 0,2 mm'ye çekmek tutarlılık sağlar. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:**
  - 50 ağın tamamı eşleşiyor. GND ağında 36 düğüm var, kartta da 36 GND pedi var.
  - Brifin istediği U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1'in bütün pedleri doğru ağda. J2.RN boşta.
- **U1 (LM386):**
  - Pin–ağ: 1 = R8-Pad1 (GAIN), 2 = GND (−IN), 3 = P2-Pin_1 (+IN), 4 = GND, 5 = C14-Pad1 (OUT), 6 = /V2, 7 = BYPASS, 8 = C11-Pad2 (GAIN).
  - Pedler 1,6 × 3,6; uzun kenarları satıra dik.
- **U2 (TDA2003):** 1 = U2-+, 2 = U2--, 3 = GND, 4 = C25-Pad1, 5 = /V12. Pedler 2,6 × 3,4.
- **Q1 (BF245B):** 1 = G (49; 71,5), 2 = S (46,46; 68,96), 3 = D (49; 66,42). Netlistteki pin işlevleri (G_1, S_2, D_3) ve serigrafideki G/S/D yazıları tutarlı.
- **Elektrolitikler:** 12 elektrolitiğin hepsinde ped 1 (+, yuvarlatılmış dikdörtgen) DC olarak yüksek tarafta: C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23, C25.
- **Diyotlar:**
  - D1: K = /V12, A = P5.
  - D2: K = GND, sol ped (188,73).
- **Teller:**
  - 17 tel, 34 delik. Her telin iki ucunda aynı ağdan bir delik var.
  - Hepsi yatay ya da dikey, en uzunu 21 mm; birbirini kesen ya da başka telin deliğinin üstünden geçen yok.
  - Halka: delikler 0,85 mm, GÜÇ telleri 0,95 mm.
  - 85 parçanın 85'inde de F.Cu gövde yasak alanı var (35777–38411) ve DRC temiz. Ayrıca T1, T3, T5–T7, T10–T17 için gövde ve ped mesafelerini elle ölçtüm. En yakınları: T7 deliği ile TB1 gövdesi 0,35 mm; T1 delikleri ile pot gövdeleri 0,7 mm.
- **Sabit genişlik:**
  - İz genişliği yalnız 2,0 ve 2,5 mm.
  - /V12, /V3, TB1-Pin_1, P4, D1-A, C25-Pad2 ve TB2-Pin_1 baştan sona 2,5 mm.
  - /V2'de tek 2,0 mm parça U1.6'ya giren son 1 mm (34678).
  - Pedler izden geniş. En dar farklar: U2.4/U2.5 2,6 > 2,5; J2.R 2,6 > 2,5.
- **Oval ped girişleri ve boşluklar:** U1.1, U1.3, U1.6, U1.7, U1.8, D2.2 ve TR1.1'de iz uzun uçtan giriyor. İz ucu ile komşu ped arası 0,81–0,95 mm.
- **GND dönüş yolu:**
  - TB2.2 → (ada 5) → T7 + T15 GÜÇ → TB1.2/C7.2 adası → T6 GÜÇ (+ T14) → U2.3 adası.
  - U2.3 adası V12 izleriyle (x = 193 ve C7.1 köşegeni) ayrılmış; poligon 40247–40358.
- **DRC / ERC:**
  - DRC'de 207 kayıt, hepsi `silk_*`.
  - Yok sayılan kontroller README 37–39 ile tutarlı.
  - `.drl` (09:27:38) ve DRC (09:27:40) aynı kart üzerinde.
  - ERC'de 122 uyarı, hepsi `lib_symbol_issues`.
- **Diğer:**
  - Kenar: kart (30; 9,48)–(215; 126), kaplama 1 mm içeride. `min_thickness` 1,5, boşluk 0,8.
  - En küçük halka 0,4 mm (oval pedler, J2.RN).
  - Lazer SVG'si aynalı (`scale(-1`).
  - Ön panel sırası korunmuş: J1 42, RV4 64, RV1 86, (SW1 kablo), RV2 129, RV3 153, J2 ≈175, D2 190.

## 5. Doğrulanamayanlar

- **Kaplamanın geri kalanındaki darboğazlar:** 1,5 mm altını yalnız güç ve dönüş yolu ile D2/C25 çevresinde aradım; 11 dolgu adasının hepsini taramadım.
- **TB1/C7 adasının poligonu:** Bu adanın (T6, T7, T14 ve T15'in batı uçları) dolgu poligonunu tek tek okumadım. Sürekliliğini iz geometrisinden çıkardım; bunu `unconnected_items: []` ve önceki raporun "C24.2 yanında ≈4,6 mm" ölçümü destekliyor.
- **Soğutucu:** Ayak izindeki soğutucu çizimi kart içine y 9,48 → 15,98 kadar giriyor ve U2.2/U2.4 pedlerinin üst kısmıyla örtüşüyor. Gerçek soğutucunun pedlere ya da tellere değip değmediğini `parca-gorselleri/` olmadan doğrulayamadım.
- **Uç bloklarının kablo girişi:** TB1 ve TB2'de kablonun hangi yönden girdiğini ve F1, J2 ve D2'ye çarpıp çarpmadığını doğrulayamadım.
- **Veri sayfaları:** BF245B ve TDA2003'ün fiziksel bacak sırasını ve PJ-324M'nin gövde malzemesini dosyalardan doğrulayamadım.
- **Baskı çıktıları:** Lazer PDF'lerinin ölçeğini ve 1000 dpi PNG'yi incelemedim. `sema.pdf`'yi açmadım; şemanın değişmediğini netlist eşleşmesine ve `schematic_parity: []` kaydına dayanarak söylüyorum.
- **KiCad DRC:** Kendim çalıştıramadım (bu oturumda kabuk erişimi yoktu). `drc.json`'a ve elle yaptığım ölçümlere dayanıyorum.