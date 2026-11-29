# Bağımsız PCB inceleme raporu: kart v12-final

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` (5313–6478) içindeki 50 ağın her düğümünü `pedler.tsv` ile tek tek karşılaştırdım; sapma yok. Pinler, kutuplar, DRC (yalnız 207 serigrafi uyarısı) ve ERC (122 `lib_symbol_issues`, hata yok) temiz. Teller kurala uyuyor: 14 tel, hepsi yatay ya da dikey, en uzunu 21 mm; kesişen ya da başka telin deliğinin üstünden geçen yok.
- **Asıl sorun hoparlörün GND dönüşü.** TB2.2'nin bulunduğu kaplama adası ana GND'ye yalnız **1,40 mm genişliğinde bir boğazla** bağlı. Bu boğaz D2.2 pedi ile kart kenarı arasında. Akım oradan sonra C25.1'in yanındaki **1,8 mm şeritten** geçip T3'e ulaşıyor. Bu, iki kuralı birden çiğniyor: "ana GND ≥ 2,5 mm ya da GÜÇ TELİ" ve "1,5 mm altında bakır yok". v12'de TB2 için ayrı bir GÜÇ teli vardı; bu sürümde kaldırılmış.
- **İkinci sorun oval ped girişleri.** U1.1, U1.5, U1.8 ve D2.2'de iz pede "uzun ucundan" girmiyor. Bu dört noktada iz ucu komşu pede tam 0,80 mm kalıyor.

**Karar: DÜZELTME GEREK.** Kart elektriksel olarak doğru. #1 kullanıcının güç kuralını çiğniyor ve kenarda kopma riski taşıyor; #2 de bir kullanıcı kuralını çiğniyor.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v12)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | "T1" etiketi T2'nin ucundaydı | **Düzeltildi** | Teller yeniden numaralanmış. "T1" (143,5; 112,3), kendi telinin (y = 114,5) 2,2 mm kuzeyinde (`.kicad_pcb` 33251–33253, 35609–35613). |
| 2 | T4 ve T6 etiketleri yanlış tele yakındı | **Düzeltildi, yeni küçük sorun var** | "T4" (70,18; 67,23), kendi teli y = 69,43'te. "T6 GÜÇ" (191; 29,8), kendi teli y = 32'de. Yeni sorun: "T12" etiketi T3'e daha yakın (bulgu #3). |
| 3 | C25-Pad1 izinin bir bölümü 1,8 mm | **Düzeltildi** | 2,5 mm: U2.4 → C25.1 → R27.1. 2,0 mm yalnız U2.4 → R25 geri besleme kolu (34766–34789). |
| 4 | İnce GND telleri yedeksiz | **Aynı, sayı azaldı** | 8 zorunlu tel 1,0 mm: T5, T7, T8, T9, T10, T11, T13, T14. T12 yedek (`istatistik.json`, README 56–66). |
| 5 | 0,80 mm sınır boşluklar | **Kısmen** | DIP, TR1 ve LED pedleri arası artık 0,94 mm. Küçük elektrolitlerde hâlâ 0,80. Yeni 0,80'ler iz uçlarında (bulgu #2). |
| 6 | Gürültü / yerleşim | **Aynı** | Bulgu #6 |
| 7 | /V12 her yerde 2,0 mm idi | **Düzeltildi** | /V12 2,50 / 2,50 (`ag_iz_genislikleri.tsv` 2) |
| — | v12'de "doğrulanamadı" kalan GND topolojisi | **İncelendi** | Dolgu poligonlarını izledim. TB2.2 bölgesinde kusur buldum (bulgu #1). |
| — | Soğutucu ölçüsü | **Doğrulanamadı** | `parca-gorselleri/` klasörü yine yok (Glob listesinde görünmüyor). |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **Hoparlör GND dönüşü (TB2.2) 1,40 mm'lik bir boğazdan geçiyor.**<br>• TB2.2 ve D2.1'in bulunduğu ada her yönden kapalı:<br>  – batıda C25-Pad2 izi, R3.2, TB2.1/TB2-Pin_1 izi ve J2 pedleri (J2.S ↔ J2.TN arası 2,87 mm; dolgunun geçmesi için 3,1 mm gerekir),<br>  – doğuda D2-A izi (x = 194,9).<br>• Adanın tek çıkışı D2.2 pedinin altı. Orada ped boşluğu y = 123,60'ta bitiyor, dolgu sınırı y = 125'te. Aradaki bakır 1,40 mm.<br>• Akım sonra sağ kenardan yukarı çıkıyor. C25.1'in yanındaki şerit 1,8 mm (x 212,2 → 214). Oradan T3 GÜÇ teline ve U2.3'e ulaşıyor.<br>• İki kural birden çiğneniyor: ana GND ≥ 2,5 mm / GÜÇ TELİ ve "1,5 mm altında bakır yok".<br>• Boğaz kart kenarından 1 mm içeride. Kenar kesilirken ya da asit fazla yerse koparsa TB2.2 boşta kalır ve hoparlör susar. DRC bunu yakalayamaz. | • `.kicad_pcb` 39367–39369: dolgunun alt kenarı y = 125, x 178,05 → 213,25.<br>• 39404–39416: D2.2 boşluk sınırı, alt noktası y = 123,6005.<br>• 35153–35173: D2-A izi.<br>• 35409–35453: C25-Pad2 izi.<br>• 39391–39400: TB2.1 ve R3.2 sınırları.<br>• 39450–39452 ve 38300: C25.1 yanındaki şerit (x 212,2) ve dolgu dış sınırı (x 214).<br>• `ONCEKI_RAPOR.md` 68–70: v12'de TB2.2 → T9 GÜÇ teli vardı. | • TB2.2 adasını ana GND'ye kalın kabloyla bağlayın: bir GÜÇ teli (Ø3,2 / 1,3 mm delik) ekleyin. Örneğin adanın içinden (≈191; 114) doğudaki dolguya ya da TB1.2/C7 adasına yatay bir tel. Yer uygunluğunu kontrol edin.<br>• Ya da D2-A izini, ada ile doğu arasında ≥ 3,1 mm bırakacak biçimde yeniden yönlendirin.<br>• C25.1 yanındaki 1,8 mm şeridi de bir GÜÇ teliyle atlatın. |
| 2 | ÖNEMLİ | **Dört oval pedde iz "uzun uçtan" girmiyor.** Kural: iz pede ucundan girer ve ped ucunda biter.<br>• U1.1: iz batıdan, yandan girip ped merkezinde (79,44; 81,5) bitiyor.<br>• U1.5: iz doğudan, yandan girip merkezde (87,18; 73,88) bitiyor.<br>• U1.8: iz uzun uçtan giriyor ama merkeze (79,44; 73,88) kadar uzanıyor.<br>• D2.2: iz çapraz geliyor ve pedin yan kenarında (192,01; 120,26) bitiyor; iz ucu ped dışına taşıyor (x 193,0 > 192,07).<br>• U1.1, U1.5 ve U1.8'de iz ucu ile komşu ped (U1.2 / U1.6 / U1.7) arası tam **0,80 mm**. İz 0,06 mm kaydırılarak sınırda tutulmuş. README 25 bu durumu "0,74 mm kalırdı" diye tarif ediyor; kayan iz ancak 0,80'e çıkıyor.<br>• Doğru girişler: U1.3, U1.6, U1.7 ve TR1.1. | • 35177–35189 (U1.1)<br>• 35513–35541 (U1.5)<br>• 35321–35333 (U1.8)<br>• 35161–35165 (D2.2)<br>• Doğru örnekler: 34238–34239, 34598–34599, 34718–34719, 35241–35242 | İzleri ped ucunda bitirin: U1.1 için y = 83,1, U1.5 ve U1.8 için y = 72,28, D2.2 için y = 119,4. Uç pinlerde (1, 5, 8) iz dışarıdan dikey gelebilir. |
| 3 | KÜÇÜK | **"T12" etiketi T3'e daha yakın.** Etiket (193; 24,8). T3 teli y = 23'te (1,8 mm uzakta), T12 teli y = 27'de (2,2 mm). Montajcı kalın T3 kablosunun yerine ince teli takabilir. | 33295–33297, 33373–33387 | Etiketi T12'nin güneyine, ≈(193; 29) civarına taşıyın. T6 etiketiyle çakışmamasına dikkat edin. |
| 4 | KÜÇÜK | **README ile kart uyuşmuyor.** README 28'de "U2.3 pininden aşağı sabit GND saplaması" yazıyor. Kartta böyle bir iz yok: GND alt-yüz izlerinin toplamı 32,4 mm ve U2.3 çevresinde hiç GND izi yok. U2.3'e dolgu alttan yaklaşık 3,5 mm genişlikle bağlanıyor; bu yeterli. | • GND izleri: 33621–33764<br>• `ag_iz_genislikleri.tsv` 5 | README'yi düzeltin. |
| 5 | NOT | **TDA2003 geri besleme kolu 2,0 mm. İstisnayı uygun buluyorum.**<br>• R25 = 220 Ω olduğundan bu koldan geçen akım tepe değerde ≈ 6 V / 222 Ω ≈ 27 mA. 2,0 mm fazlasıyla yeter.<br>• İz kart kenarından 1,12 mm, U2.2'den 0,98 mm uzakta.<br>• Hoparlör yolunun tamamı 2,5 mm: U2.4 → C25 → J2.T/R → TB2. Zobel kolu da (R27.1) 2,5 mm. | 34766–34821 | Bilgi amaçlı. |
| 6 | NOT | **Gürültü / yerleşim.**<br>• Giriş zinciri x < 61'de: J1.T (40,75; 103,5) → R5 → Q1. Güç katı x > 140'ta. Aradaki mesafe iyi.<br>• Ancak Q1-G ağı 64,1 mm uzun, çünkü R6 (1 MΩ) Q1'den çok uzakta (46,5; 28,5). Yüksek empedanslı geyt düğümü uğultu toplamaya yatkın.<br>• Q1-D ağı da 122,8 mm. | • `ag_iz_genislikleri.tsv` 39–40<br>• `pedler.tsv` 84, 140–141 | İleride R6'yı Q1'in yanına alın. |
| 7 | NOT | **U1.7 izi DIP satırlarının arasından geçiyor.** BYPASS izi y = 77,48'de, U1.8'e 0,80 mm, U1.1'e 1,22 mm uzakta. Bu "pinler arası" yasağına girmiyor (komşu pinlerin arası değil), ama kart üzerindeki en dar noktalardan biri. | 34717–34730 | Asitten sonra büyüteçle kontrol edin. |
| 8 | NOT | **J2.S GND'ye bağlı değil.** J2.S, R28 (10 Ω) ve R29 (330 Ω) üzerinden bağlı; bu şemadan geliyor. Jak gövdesi metal bir panele ve oradan J1'in GND'sine değerse R29 kısa devre olur ve kulaklığa tam çıkış gelir. | `netlist.net` 6086–6105 | Montajda J2'nin panelden yalıtıldığından emin olun. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamı eşleşiyor.
  - GND ağında 36 düğüm var; kartta da 36 GND pedi var.
  - Brifin istediği U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1'in bütün pedleri doğru ağda.
  - J2.RN boşta.
- **U1 (LM386):**
  - Pin–ağ: 1 = R8-Pad1, 2 = GND, 3 = P2 (+IN), 4 = GND, 5 = C14-Pad1 (OUT), 6 = /V2, 7 = BYPASS, 8 = C11-Pad2.
  - Dizilim: pin 4'ün karşısında pin 5; üstten bakışta saat yönünün tersine sıralı.
  - Pedlerin gerçek yönü 1,6 × 3,6 (pad açısı 90°), uzun kenar satıra dik.
- **U2 (TDA2003):** 1 = U2-+, 2 = U2--, 3 = GND, 4 = C25-Pad1, 5 = /V12. Pedler 2,6 × 3,4; aynı sıradakiler arası 0,8 mm, çaprazdakiler arası ≈ 0,76 mm (DRU istisnası 0,7).
- **Q1:** 1 = G, 2 = S, 3 = D. Hem netlist hem ayak izi pin numaraları tutarlı; pedler arası 1,09 mm. README'deki BF245 bacak sırası uyarısı yerinde (NXP'de 1 = D).
- **Elektrolitikler:** 12 elektrolitiğin hepsinde ped 1 (+, yuvarlatılmış dikdörtgen) DC olarak yüksek tarafta.
- **Diyotlar:**
  - D1: K = /V12, A = P5; besleme sırası TB1 → F1 → P4 → anahtar → P5 → D1.
  - D2: K = GND, solda.
- **Teller:**
  - 14 tel, 28 delik. Her telin iki ucu aynı ağdaki bir deliğe oturuyor.
  - Hepsi yatay ya da dikey, en uzunu 21 mm, toplam 161,3 mm (`istatistik.json` ile tutarlı).
  - Kesişme ya da başka telin deliğinin üstünden geçme yok.
  - Tellerin yakınındaki gövdeleri tek tek ölçtüm (U1 soketi, C1, C2, C13, R16, R17, R20, R26, JP1, pot gövdeleri); temas yok.
- **İz genişlikleri:**
  - /V12, /V3, besleme hattı (TB1-Pin_1, P4, D1-A), C25-Pad2, TB2-Pin_1: 2,5 / 2,5.
  - /V2 2,5; yalnız U1.6'ya giren son 1 mm 2,0.
  - Diğer bütün sinyal ağları 2,0 / 2,0.
  - Pedler izden geniş. En dar fark J2.R: 2,6 mm ped, 2,5 mm iz.
- **TB1.2 ↔ C7.2 ↔ U2.3 yolu:**
  - TB1.2 ile C7.2 aynı dolgu adasında. En dar yer C24.2 yanında, ≈ 4,6 mm.
  - U2.3'e dolgu ≈ 3,5 mm genişlikle bağlanıyor.
  - Bu iki ada T6 GÜÇ teli ile, yedekte T12 ile birbirine bağlı.
- **DRC / ERC:** DRC'de 207 kayıt var, hepsi `silk_*`; `unconnected_items` ve `schematic_parity` boş. ERC'de hata yok.
- **Diğer:**
  - Kenar: kart (30; 9,48)–(215; 126), dolgu sınırı 1 mm içeride.
  - Halka: en küçük 0,4 mm (oval pedler, J2.RN).
  - Ön panel sırası korunmuş.
  - `.drl` (09:01:08) ve DRC (09:01:10) aynı kart üzerinde.
  - Lazer SVG'si aynalı (`scale(-1 1)`).

## 5. Doğrulanamayanlar

- **Kartın geri kalanındaki dolgu boğazları:** 1,5 mm altındaki boğazları yalnız güç yolu boyunca aradım. Başka 1,5 mm altı nokta olup olmadığını bütün kart için tarayamadım. Bulgu #1'deki 1,40 mm'lik boğaz, KiCad'in `min_thickness 1.5` ayarına rağmen dolguda duruyor. Bu yüzden dolguyu yeniden doldurup DRC'yi tekrar çalıştırmanızı öneririm.
- **Soğutucu ve TO-220 gövdesinin T3 / T6 tellerine mesafesi:** `parca-gorselleri/` klasörü pakette yok.
- **Veri sayfaları:** BF245B ve TDA2003'ün fiziksel bacak sırasını ve PJ-324M'nin gövde malzemesini (metal mi, plastik mi) dosyalardan doğrulayamadım.
- **Lazer çıktısı:** 1000 dpi PNG'yi ve PDF'lerin ölçeğini incelemedim.
- **`sema.pdf`:** Açmadım. Şemanın değişmediğini netlist eşleşmesine ve `schematic_parity: []` kaydına dayanarak söylüyorum.
- **KiCad DRC:** Kendim çalıştıramadım. `drc.json`'a ve elle yaptığım ölçümlere dayanıyorum.