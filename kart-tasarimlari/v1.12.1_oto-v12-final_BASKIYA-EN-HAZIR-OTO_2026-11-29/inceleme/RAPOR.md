# Bağımsız PCB inceleme raporu: kart v12-final (2. inceleme düzeltmeleri sonrası)

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` dosyasındaki 50 ağı (satır 5313–6478) `pedler.tsv` ile tek tek karşılaştırdım; sapma yok. DRC'de yalnız 207 `silk_*` uyarısı var; `unconnected_items` ve `schematic_parity` boş. ERC'deki 122 kaydın hepsi `lib_symbol_issues`.
- **Önceki raporun iki ÖNEMLİ bulgusu düzelmiş:**
  - U1.5'te C14 izi artık pede yandan değmiyor. Pedle arasında 0,98 mm boşluk var ve iz pede alt ucundan giriyor.
  - D2 altındaki 1,40 mm GND şeridi, dolgu yasağı alanıyla kaldırılmış.
- **Kalan sorunlar küçük:**
  - "T14" etiketi hâlâ yerinde duruyor; README'deki "etiketler düzeltildi" ifadesi bu etiket için doğru değil.
  - C1'in GND'si hâlâ tek ince tele bağlı (README bunu açık konu olarak yazıyor).
  - Dolguda pede yapışık, 1,5 mm'den ince sivri uçlar var. Tasarımcı bunları biliyor ve README'ye yazmış.

**Karar: GEÇTİ.** Kart elektriksel olarak doğru. Kalanlar KÜÇÜK ve NOT düzeyinde; baskıdan önce düzeltilmeleri iyi olur ama zorunlu değil.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | D2.2 altında 1,40 mm GND şeridi | **Düzeldi** | • `.kicad_pcb` 40375–40405: `dolgu_yok_D2_alti` alanı (x 189,5–197, y 122,6–126, `copperpour not_allowed`).<br>• Dolgu poligonu 39536–39582: sınır x = 197'de y 122,6 → 124,25, x = 189,5'te y 122,59 → 124,25. D2.2'nin altında artık bakır yok; dolgu D2.2 ile iz boşluğunun çevresinden dolaşıyor. |
| 2 | U1.5'te yandan temas | **Düzeldi** | • `.kicad_pcb` 35633–35696: dikey iz x = 89,9'a alınmış. Bakır x 88,9'dan başlıyor, U1.5 ped kenarı 87,92'de: boşluk **0,98 mm**.<br>• Yol: köşegen (89,9; 76) → (88,42; 77,48), sonra satır arası y 77,48'den (87,12; 77,48) → (87,12; 75,48). İz pede alt ucundan giriyor.<br>• İz ucu ile U1.6 pedi arası ≈ 0,81 mm, satır arası parça ile U1.4 arası 1,22 mm (hesap). |
| 3 | "T14" etiketi T3'e daha yakın | **Düzelmedi** | Bulgu #1 |
| 4 | C1 GND'si tek zil teline bağlı | **Aynı** (README'de açık konu olarak yazılı) | Bulgu #2 |
| 5 | Net-(J2-PadS) 2,5 mm | **Düzeldi** | • `ag_iz_genislikleri.tsv` 34: 2,00/2,00.<br>• `.kicad_pcb` 35578–35598: üç parça da `width 2`. |
| 6 | T3 notu abartılı | **Aynı** (bilgi) | README 54 değişmemiş |
| 7 | Geri besleme kolu 2,0 mm | Değerlendirme aynı | Bulgu #6 |
| 8 | Gürültü / R6 uzakta | **Aynı** | R6 (46,5; 28,5) (`pedler.tsv` 141); Q1-G izi 64,1 mm (`ag_iz_genislikleri.tsv` 41) |
| 9 | U1.7 izi DIP satırları arasından geçiyor | **Aynı** | 34798–34812: y 77,48. U1.8'e 0,80 mm |
| 10 | DRU'da jak kenar sınırı 0,1 mm | **Aynı** (README'de açık konu olarak yazılı) | `amfi_yeni.kicad_dru` 15–17 |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | KÜÇÜK | **"T14" etiketi hâlâ T3 teline daha yakın.**<br>• Etiket (193; 24,8)'de, 1,6 mm yazı.<br>• T3 GÜÇ teli y = 23'te: 1,8 mm uzakta. T14 teli y = 27'de: 2,2 mm uzakta.<br>• Bu sürümde "T3 GÜÇ" diye ayrı bir etiket eklenmiş (195,5; 20,8). Bu karışıklığı azaltıyor, ama "T14" yazısı hâlâ iki telin arasında ve T3'e daha yakın.<br>• README 5'teki "tel etiketleri kendi teline belirgin biçimde daha yakın" ifadesi bu etiket için doğru değil. | • `.kicad_pcb` 33295–33305 (T14 etiketi), 33306–33316 (T3 etiketi)<br>• 33406–33419 (iki tel) | Etiketi T14'ün güneyine, ≈(193; 28,6) civarına taşıyın. "T6 GÜÇ" etiketi (191; 29,8) ile çakışırsa onu da T6'nın güneyine, ≈(191; 34)'e alın. |
| 2 | KÜÇÜK | **C1'in (2200 µF, /V12) GND'si hâlâ tek zil teline bağlı.**<br>• Yol: C1.2 → 2,0 mm iz → T11 (1,0 mm, delik 0,9) → R17.2.<br>• TDA2003'ün besleme akımının C1'den gelen kısmı bu telden ve R17.2 (ton yığını GND'si) noktasından dönüyor.<br>• README 5 bunu açık konu olarak yazıyor ("ikinci tel sığmadı"). | • `.kicad_pcb` 33390–33395 (T11), 33534–33539 ve 33598–33603 (Ø2,6 / 0,9 delikler)<br>• 33718–33787 (C1.2 → (143,5; 40) ve (153,5; 40) → R17.2 izleri) | • En azından T11'in deliklerini GÜÇ teli ölçüsüne (Ø3,2 / 1,3) büyütmeyi deneyin. Batı ucu ile R1.1 pedi arası ≈1,6 mm görünüyor; doğu ucunun komşularını ölçemedim.<br>• Olmazsa README'deki "iki ucunu ölçün" notu yeterli. |
| 3 | KÜÇÜK | **GND dolgusunda pede yapışık, 1,5 mm'den ince sivri uçlar var.**<br>• Kullanıcı kuralı "1,5 mm altında bakır YOK (kaplama dahil)" diyor. Tasarımcı 8 küçük bölge olduğunu README 5'te yazmış.<br>• Elle bir tanesini doğruladım: D2.1'in doğusunda dolgu sınırı x = 189,67 (y 120,39–122,12). D2.1 pedinin kenarı 189,53'te, yani pede yapışık ≈0,14 mm genişlikte bir şerit var.<br>• Akım taşımıyor, ama asitte kalkıp komşu ağa değme riski çok düşük de olsa var.<br>• README 28'deki "kartta 1,5 mm altında bakır yok" ifadesi, README 5 ile çelişiyor. | • `.kicad_pcb` 39578–39581<br>• `pedler.tsv` 60 (D2.1: 188,73; 121; 1,6 × 3,6)<br>• README 5 ve 28 | • İsterseniz bu bölgelere küçük dolgu yasağı alanları koyun.<br>• Ya da README 28'i "sivri uçlar hariç" diye düzeltin. |
| 4 | NOT | **Kural dosyasında jak kenar sınırı hâlâ 0,1 mm**; gerçek en yakın değer 0,2 mm (J2.S alt kenarı 125,8, kart kenarı 126). | `amfi_yeni.kicad_dru` 15–17; `pedler.tsv` 69 | 0,2 mm'ye çekin (README'de açık konu olarak yazılı). |
| 5 | NOT | **"J2 RN bosta pin" kuralı RN'ye karşı bütün ağlar için 0,1 mm boşluğa izin veriyor**, yalnız J2.R için değil.<br>• R ile RN'nin düz kenarları arası ≈0,10 mm (README "~0,15" diyor). Pratikte köprü olur, ama RN boşta olduğu için devreyi etkilemez (brifteki istisna).<br>• Bugün RN'nin çevresinde başka ağ yok. J2.S izi RN'ye ≈2,7 mm uzakta (hesap). | `amfi_yeni.kicad_dru` 18–20; `pedler.tsv` 67–68 | Kuralı `B.Pad_Number == 'R'` koşuluyla daraltın; ileride başka bir iz RN'ye 0,1 mm'ye kadar yaklaşırsa DRC bunu görmez. |
| 6 | NOT | **TDA2003 geri besleme kolu 2,0 mm: istisnayı uygun buluyorum.**<br>• Yol: U2.4 → y 11,6 → x 169,16 → R25.2.<br>• R25 = 220 Ω, tepe akım birkaç on mA. 2,0 mm fazlasıyla yeter.<br>• İz pede uzun ucundan (kuzeyden) giriyor. U2.2'ye uzaklığı 0,98 mm, kart kenarına 1,12 mm.<br>• Hoparlör yolunun kalanı 2,5 mm. | `.kicad_pcb` 34839–34902 | — |
| 7 | NOT | **Gürültü / yerleşim (değişmedi).**<br>• Giriş zinciri x < 61'de: J1.T → R5 → Q1 (49; 71,5). Güç katı x > 140'ta. Aradaki mesafe iyi.<br>• Q1-G izi 64,1 mm, çünkü R6 (1 MΩ) (46,5; 28,5)'te; yüksek empedanslı uzun bir iz. | • `pedler.tsv` 84, 139–142<br>• `ag_iz_genislikleri.tsv` 41 | İleride R6'yı Q1'in yanına alın. |
| 8 | NOT | **U1 satır arası kalabalık.** y 77,48'de iki iz var:<br>• U1.7 BYPASS (x 75,05–82,04): U1.8'e 0,80 mm.<br>• C14 izi (x 87,12–88,42).<br>İkisinin arası 3,08 mm; kurala uyuyor. | `.kicad_pcb` 34798–34812, 35641–35672 | Asitten sonra büyüteçle kontrol edin. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:**
  - 50 ağın tamamı eşleşiyor.
  - GND ağında netlistte 36 düğüm var, `pedler.tsv`'de de 36 GND pedi var.
  - Brifte istenen U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1'in bütün pedleri doğru ağda. J2.RN `unconnected` olarak duruyor.
- **U1 (LM386):** 1 = R8-Pad1 (GAIN), 2 = GND, 3 = P2-Pin_1 (+IN), 4 = GND, 5 = C14-Pad1 (OUT), 6 = /V2, 7 = BYPASS, 8 = C11-Pad2 (GAIN).
- **U2 (TDA2003):**
  - 1 = U2-+, 2 = U2--, 3 = GND, 4 = C25-Pad1, 5 = /V12.
  - Pedler 2,6 × 3,4. Tek numaralı pinler y 18,98'de, çift numaralılar y 15,28'de. Gövde ve sekme ayak izinde kart kenarı tarafında (yerel y −6,93 / −8,31).
- **Q1 (BF245B):**
  - Ped 1 = G (49; 71,5), ped 2 = S (46,46; 68,96), ped 3 = D (49; 66,42). Netlistte de G_1, S_2, D_3.
  - Serigrafide G yazısı ped 1'in, D yazısı ped 3'ün, S yazısı ped 2'nin yanında (`.kicad_pcb` 18801–18868).
- **Elektrolitikler:** ped 1 (+, yuvarlatılmış dikdörtgen) DC olarak yüksek tarafta: C1, C7 (/V12), C3, C8 (/V2), C5 (/V3), C9 (Q1-S), C11 (R8 tarafı), C12 (BYPASS), C14 (U1.5), C22 (U2.1), C23 (R26 tarafı), C25 (U2 çıkışı).
- **Diyotlar:**
  - D1: K = ped 1 = /V12, A = P5. Serigrafide "K" var.
  - D2: K = ped 1 = GND (sol), A = ped 2. Serigrafide K/A yazıları doğru pedlerin yanında (16862–16874).
- **Teller:**
  - 17 tel, 34 delik. Her telin iki ucunda aynı ağdan bir delik var.
  - Hepsi yatay ya da dikey (uç koordinatlarında x ya da y aynı). En uzunu 21 mm (T1).
  - Dikey teller (T5, T8, T16) hiçbir yatay telin aralığına girmiyor; kesişen tel yok.
  - Halka: normal delikler 0,85 mm, GÜÇ telleri 0,95 mm.
- **Sabit genişlik:**
  - İz genişliği yalnız 2,0 ve 2,5 mm (`istatistik.json`).
  - /V12, /V3, TB1-Pin_1, P4, D1-A, C25-Pad2 ve TB2-Pin_1 baştan sona 2,5 mm.
  - /V2'de tek 2,0 mm parça U1.6'ya giren 1 mm'lik son parça (34678–34683).
  - C25-Pad1'de 2,0 mm yalnız geri besleme kolunda.
- **Oval ped girişleri:** U1.1, U1.3, U1.5, U1.6, U1.7, U1.8, TR1.1 ve D2.2'de iz pede uzun ucundan giriyor. Komşu pede en yakın uzaklık ≈0,81–0,86 mm (hesap).
- **Ped > iz:** U2.4/U2.5 2,6 > 2,5; J2.R 2,6 > 2,5; J2.T/TN 3,0 > 2,5; J2.S 3,0 > 2,0; küçük elektrolitikler 2,7 > 2,5 ya da 2,0; Q1 2,5 > 2,0.
- **GND dönüşü:** TB2.2 adası → T7 + T15 GÜÇ → TB1.2/C7.2 adası → T6 + T3 GÜÇ (+ T14) → U2.3 adası. GÜÇ telleri 1,6 mm, delik 1,3.
- **DRC / ERC:**
  - DRC'de 207 kayıt, hepsi `silk_*`. Yok sayılan kontroller README 37–39 ile tutarlı.
  - `.drl` (09:45:41) ve DRC (09:45:43) aynı kart üzerinde çalışmış.
  - ERC'de 122 kayıt, hepsi `lib_symbol_issues`.
- **Diğer:**
  - Lazer SVG'si aynalı (`scale(-1 1)`, satır 9204).
  - Ön panel sırası korunmuş: J1 ≈42, RV4 64, RV1 86, (SW1 kablo), RV2 129, RV3 153, J2 ≈175, D2 190.

## 5. Doğrulanamayanlar

- **Dolgunun tamamı:**
  - README'deki "8 sivri uç" sayısını doğrulayamadım; yalnız bir tanesini (D2.1) elle buldum.
  - Diğer adaların sürekliliği için `unconnected_items: []` kaydına dayanıyorum.
  - `araclar/darserit.py`, `ovalkontrol.py` ve `telkural.py` pakette yok.
- **Tel ↔ gövde mesafeleri:** Her teli tek tek ölçmedim. F.Cu gövde yasak alanlarının (`govde_*`, 35801'den sonra) varlığına ve temiz DRC'ye dayanıyorum.
- **Soğutucu:**
  - Ayak izindeki soğutucu dikdörtgeni (yerel y −17 → −3) U2'nin çift numaralı pedlerinin üst kısmına kadar iniyor.
  - Gerçek ölçüyü doğrulayamadım: `parca-gorselleri/` klasörü pakette yine yok (Glob listesi).
- **Veri sayfaları:** TDA2003 Pentawatt ve BF245B'nin fiziksel bacak sırasını dosyalardan doğrulayamadım. README 42 kullanıcıyı Q1 için uyarıyor.
- **Baskı çıktıları:**
  - PDF'lerin ölçeğini ve 1000 dpi PNG'yi incelemedim. Lazer SVG'sinin yeni dolguyu (D2 altı) içerdiğini görselden doğrulamadım.
  - Görseller (`hepsi_ustten.png`, `alt_bakir_ustten.png`) ölçüm için çok düşük çözünürlüklü; yalnız genel bakış için kullandım.
- **Şemanın değişmediği:** Kaynak şemayla karşılaştıramadım. Netlist eşleşmesine ve `schematic_parity: []` kaydına dayanıyorum; `sema.pdf`'yi açmadım.
- **KiCad DRC:** Kendim çalıştıramadım (bu oturumda kabuk erişimi yoktu). `drc.json`'a ve elle yaptığım hesaplara dayanıyorum.