# Bağımsız PCB inceleme raporu: kart v4 (v6 serisi), 12 V gitar amfisi, tek yüz

## 1. Özet ve karar

Kart şemaya uyuyor. Netlist'teki 50 ağı `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. Pin eşlemeleri ve kutuplar da doğru. DRC'de bakır ihlali, bağlantısız eleman ya da şema farkı yok. Önceki rapordan iki madde düzeltilmiş: Q1'in "G" yazısı ve README'deki tel tablosu. Ana sorunlar ise olduğu gibi duruyor: TDA2003'ün GND adası yalnız tellerle bağlı, hoparlör akımı telden geçiyor, V12 yolu hâlâ dolambaçlı. README bunları "açık konu" diye kabul ediyor.

**Yeni bir bulgu var:** GND kaplaması kart kenarına yaklaşık 0,1 mm'ye kadar uzanıyor. Kenar kuralı 1 mm, ama DRC bunu yakalamamış. Lazer dosyasında da bakır kenara kadar gidiyor.

**Karar: DÜZELTME GEREK.** Kritik bir elektrik hatası bulmadım.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v2 incelemesi)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | U2.3 GND adası yalnız iki telle (W1/W2, şimdi T10/T11) bağlı | **Düzeltilmedi.** GND kaplaması hâlâ 4 parça. 4. ada U2.3'ten (185,8; 37,0) başlıyor; içinde U2.3, C1.2, C6.2, C23.2 ve R24.2 var. Adanın GND yolları dışarı çıkmıyor: U2.3 saplaması, R24.2→C6.2→(153,7; 44,2) geçişi ve C23.2→C1.2→(165,9; 58,2) geçişi. Adanın tek dış bağlantısı T10 ve T11 telleri. README bunu "açık konu" sayıyor ve tellere "ZORUNLU" notu eklemiş. | `.kicad_pcb` 41825 (zone), filled_polygon 41845 / 42915 / 43384 / 43520; GND yolları 35494, 35742, 36142, 36191, 36439, 36599; teller 35414 ve `istatistik.json` |
| 2 | Hoparlör akımı telden geçiyor | **Düzeltilmedi.** C25-Pad1 ağında 56,7 mm tel var (T5 + T1), TB2-Pin_1 ağında 37,6 mm (T2). | `ag_iz_genislikleri.tsv` 27, 55; `.kicad_pcb` 36727–36747 |
| 3 | V12 yolu dolambaçlı ve ince | **Düzeltilmedi, biraz kötüleşmiş.** Yol hâlâ D1.K (185; 96,5) → x≈150 → C1+. 1,5 mm segmentler: 36879, 36895, 36903, 36967, 37175. 1,6 mm segmentler: 36991, 37167. x=189,5'teki C7→U2.5 yolu v2'de 3 mm'ydi, şimdi 2,5 mm (37071). V12'nin en kalın yeri 2,5 mm. | `.kicad_pcb` belirtilen satırlar; `ag_iz_genislikleri.tsv` 2 |
| 4 | Q1'in "G" yazısı pedlerin arasında | **Düzeltildi.** Ayak izi 90° dönük. G yazısı (50,45; 72,35)'te, G pedinin dışında. D yazısı (50,45; 61,57)'de, D pedinin dışında. S yazısı S pedinin solunda. | `.kicad_pcb` 30904, 31085–31108 |
| 5 | U1.2 ayrı GND adasında, yalnız tek telle bağlı | **Kısmen.** Bakır bağlantı eklenmemiş; 3. ada (62–85 / 74–99) duruyor. README'ye T9 için "ZORUNLU" notu eklenmiş. | filled_polygon 43384; `README.md` 61 |
| 6 | README tel tablosu yanıltıcı | **Düzeltildi.** Tablo artık fiziksel tel bazında, 12 satır. Uzunluklar `istatistik.json` ile tutuyor (T1 38,5; T2 = 3,3+3,0+5,0+6,8+19,5 = 37,6; T5 = 12,4+5,8 = 18,2). Ama README'de başka hatalar var (bkz. bulgu #5). | `README.md` 51–64 |
| 7 | Teller çok ve uzun | **Aynı.** 12 tel, toplam 195,9 mm. | `istatistik.json` 17–18 |
| 8 | Dar halkalar | **Kısmen.** U1 pedi 1,74×4,0, TR1 ve D2 pedleri 1,74×3,8 olmuş; bakır alanı artmış. Dar yöndeki halka hâlâ 0,47 mm. J2 R ve RN pedlerinde halka 0,40 mm. | `pedler.tsv` 60–61, 67–68, 165–175 |
| 9–11 | Giriş yolu, DRC'de yok sayılanlar, MH/ERC | **Aynı** (NOT düzeyi). | — |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **TDA2003'ün GND'si kartın geri kalanına yalnız T10 ve T11 telleriyle bağlı** (önceki #1). Besleme dönüşü şu yoldan geçiyor: TB1.2 → C7.2 → x=192 yolu → y=77,16 yolu (2,5 mm) → R17/R31 tarafındaki ana ada → T10/T11 → 4. ada → U2.3. Yani C7 (1000 µF) ve C2 (100 nF) TDA2003'ün besleme pinine fiziksel olarak yakın, ama eksi uçlarından U2.3'e dönüş yolu 80 mm'den uzun ve iki tel ile dört geçiş deliğinden geçiyor. Bu, salınım ve uğultu riski demek. Tellerden biri lehimlenmezse güç katının GND'si tek tele kalır. | GND yolları 36215, 36359, 35614, 35806, 36263, 36623, 35542; ada sınırları filled_polygon 42915 (sağ şerit) ve 43520 (U2.3 adası) | D1.K'den C7+/U2.5'e kısa ve kalın bir V12 yolu açın; C1+ ile V12 arasındaki çaprazı kaldırın. Böylece U2.3, C1.2, C7.2, TB1.2 ve TB2.2 tek bir bakır adada buluşur. |
| 2 | **ÖNEMLİ** | **GND kaplaması kart kenarına yaklaşık 0,1 mm'ye kadar uzanıyor** (yeni ya da daha önce gözden kaçmış). Kenar çizgisi (30,30)–(215,126). Kaplama sağda x=214,8995'a, solda x=30,1005'e, altta y=125,8995'a, üstte y≈30,12'ye kadar geliyor. Kullanıcı kuralı ve `.kicad_dru`'daki "Bakir kenar boslugu" 1,0 mm diyor; J1/J2 istisnası kaplamayı kapsamıyor. DRC bunu raporlamamış. Lazer PNG'sinde de beyaz (bakır) alan kenar çizgisine kadar gidiyor; 1 mm'lik siyah bir bant yok. Sonuç: kart kesilip eğelenirken bakır kalkabilir ve GND kasaya kenardan temas edebilir. | `.kicad_pcb` 35112–35120 (Edge.Cuts), 42918–42919, 42793–42795; `amfi_yeni.kicad_dru` 4–5, 12–14; `01-...LAZER..._1000dpi.png` | Kaplamaya açıkça ≥1 mm kenar boşluğu verip yeniden doldurun. Ardından DRC'nin kaplama ile kenar arasını gerçekten denetlediğini doğrulayın. |
| 3 | **ÖNEMLİ** | **Hoparlör yolu hâlâ büyük ölçüde telden geçiyor** (önceki #2). U2.4 → 2,5 / 2,2 / 1,8 mm bakır → geçiş deliği (193,5; 39,1) → T5 (18,2 mm) → geçiş deliği (185,1; 53,66) → 2,5 mm bakır → R25.2 → T1 (38,5 mm, R25 bacağıyla aynı 1,2 mm deliği paylaşıyor) → geçiş deliği (183,7; 92,1) → C25. Hoparlör tarafında da J2.TN → T2 (37,6 mm, 4 büküm) → TB2.1 var. Akım taşıma açısından zil teli yeterli, ama "az ve kısa tel" kuralına uymuyor. | `.kicad_pcb` 36727–36819, via'lar 36750–36771, 38702–38715 | U2, R25, C25 ve R27'yi yan yana toplayın; TB2'yi J2'nin yanına alın. |
| 4 | **ÖNEMLİ** | **V12 yolu dolambaçlı** (önceki #3). D1.K'den C1+'ya giden yol yaklaşık 160 mm. Yükün tamamı D1'in köşesinden 1,5 mm'lik segmentle giriyor (186,6; 90,9 → 94,9). 2 A için 1,5 mm teknik olarak yeterli; ama "tercihen ≥2 mm" tercihine ve README'deki "besleme hedefi 3,0 mm" ifadesine uymuyor. Ayrıca bu yol GND kaplamasını bölen etkenlerden biri. | 36879, 36967, 36903, 37175, 36895, 36991, 37167; `ag_iz_genislikleri.tsv` 2 | #1 ile birlikte çözün. |
| 5 | KÜÇÜK | **README dosyalarla çelişiyor:** (a) "Ortak delikli pedler" listesinde D2.1 ve D2.2 "1,2 mm" olarak geçiyor. Oysa `pedler.tsv`'de D2 deliği 0,8 mm ve D2'de biten tel yok; aynı README'nin özet satırı da "küçük pedlerde ortak delik yok" diyor. (b) "Ağ başına tek tip iz genişliği" iddiası tabloyla tutmuyor: V12 1,5–2,5, GND 1,5–2,5, C25-Pad1 1,8–2,5, Q1-D 1,5–2,0 mm. (c) README'de adı geçen `amfi_yeni.kicad_pro` ve `RAPOR.md` bu klasörde yok. | `README.md` 5, 33–39, 68, 71; `pedler.tsv` 60–61; `ag_iz_genislikleri.tsv` | README'yi güncelleyin. |
| 6 | KÜÇÜK | **`alt_bakir_ustten.png` gerçek dolguyu göstermiyor.** Örneğin (≈98; 55) mm civarı bu görselde bakır. Oysa `hepsi_ustten.png`'de ve lazer PNG'sinde (aynalı) aynı alan bakırsız; kaplamanın kaldırılmış adacıkları burada. Kontrol amaçlı bakılırsa yanıltır. | üç görselin karşılaştırması | Görseli dolgudan (filled_polygon) yeniden üretin. |
| 7 | KÜÇÜK | **Teller hâlâ çok ve uzun:** 12 tel, toplam 195,9 mm. En uzunları T1 38,5 mm, T2 37,6 mm, T3 26,4 mm. Hepsi aynı ağdaki uçlara bağlı. Hiçbiri gövde yasak bölgesine ya da başka bir pede binmiyor; bu, DRC ile doğrulanıyor (bkz. "Doğru bulunanlar"). | `istatistik.json` | #1 ve #3 için yapılacak yerleşim değişikliğiyle azaltın. |
| 8 | KÜÇÜK | En dar halka J2 R ve RN pedlerinde 0,40 mm (2,4×3,2 oval ped, 1,6 mm delik). Kural (≥0,35) sağlanıyor. | `pedler.tsv` 67–68 | Elle delerken dikkat edin. |
| 9 | NOT | Giriş katı (J1 → R5 → Q1, x 40–55) güç katından uzak. TDA2003'ün giriş sinyali (C21-Pad1 ağı) 94,3 mm uzunluğunda ve kartı çapraz geçiyor. | `ag_iz_genislikleri.tsv` 23 | Sorun çıkarsa önce #1'i düzeltin. |
| 10 | NOT | DRC'de 208 kaydın hepsi serigrafi türünde. Yok sayılan kontroller: `lib_footprint_mismatch` ve `track_not_centered_on_via`. ERC'deki 122 kaydın hepsi `lib_*` türünde. | `drc.json` 5–30; `erc.json` | Bilgi amaçlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını karşılaştırdım. GND netlist'te 36 düğüm, `pedler.tsv`'de de 36 ped. J2.RN boşta. İstenen parçaların hepsi kontrol edildi: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1.
- **LM386:** 1 = R8, 2 = GND, 3 = +IN (P2/RV1.2/R7), 4 = GND, 5 = C14+/R9, 6 = /V2, 7 = C12+, 8 = C11−. Pedler 1,74×4,0 mm, ped arası boşluk 0,8 mm.
- **TDA2003:** 1 = C22+, 2 = R25/R26, 3 = GND, 4 = C25+/R25/R27, 5 = /V12. Aynı sıradaki pedler arası boşluk 1,0 mm. Gövde yasak bölgesi 180,3–191,0 × 30,4–39,3.
- **Q1:** Şemada G_1, S_2, D_3; ayak izinde aynı ped numaraları. Üçgen dizilim (0,0) / (2,54; −2,54) / (5,08; 0), pedler arası boşluk 1,09 mm.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'in hepsinde + ucu (ped 1, yuvarlatılmış kare) DC olarak yüksek tarafta.
- **Diyotlar:** D1'de K = /V12 (ped 1, kare), A = P5. D2'de ped 1 = K → GND, ped 2 = A → R3.
- **Besleme sırası:** TB1.1 → F1 (2,0 mm) → P4 (3,0 mm) … P5 → D1.A (3,0 mm).
- **Teller:** 21 geçiş deliği (Ø2,6 mm ped, 0,9 mm delik) ve 3 ortak delikli ped (R25.1, R25.2, R29.1; delikler 1,2 mm). Her tel ucu aynı ağda. 85 parçanın her birinin F.Cu üzerinde gövde yasak bölgesi var (tracks ve vias not_allowed). DRC'de kural ihlali olmadığı için telin gövde üstünden geçmediği, başka bir pede binmediği ve farklı ağlardaki tellerin kesişmediği DRC ile doğrulanıyor.
- **GND bağlantısı:** `unconnected_items` boş. Ancak bu sonuç tellere dayanıyor (bkz. bulgu #1).
- **Ön panel sırası:** J1 (42) → RV4 (64) → RV1 (86) → P1/SW1 (112) → RV2 (129) → RV3 (153) → J2 (175) → D2 (190) → P4/P5 (`yerlesim.csv`).
- **Lazer dosyası:** Aynalı (yazı ters okunuyor) ve negatif (bakır beyaz, bakırsız alan siyah), 50 mm'lik cetvel var. Dolgu `hepsi_ustten.png` ile tutarlı.
- **2,0 mm altı iz oranı:** 5,0 + 3,8 + 0,9 = %9,7. README ile tutuyor.

## 5. Doğrulanamayanlar

- **GND'nin kenara 0,1 mm yaklaşmasının nedeni:** `.kicad_pro` klasörde yok. J1/J2 için yazılmış 0,1 mm kenar kuralının kaplama dolgusuna sızmış olabileceğini düşünüyorum, ama bunu kanıtlayamadım.
- **`parca-gorselleri/`:** BRIF'te geçiyor ama klasörde yok. Jak, anahtar ve soğutucu ölçüleri, ayrıca TDA2003'ün üst kenara yakınlığı ve soğutucunun sığması kontrol edilemedi.
- **BF245B'nin gerçek bacak sırası:** Veri sayfası klasörde yok. README'deki montaj uyarısı mevcut.
- **Lazer PNG'sindeki küçük noktalar:** Geniş bakır alanlarda serpiştirilmiş noktalar var; kartta yalnız 21 via var. Bunların ne olduğunu belirleyemedim (delik merkez işareti olabilir).
- **PDF dosyaları, `.drl`, `sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesiyle doğruladım.