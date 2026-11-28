# Bağımsız PCB inceleme raporu: kart v5 (v6 serisi), 12 V gitar amfisi, tek yüz

## 1. Özet ve karar

Kart şemaya uyuyor. Netlist'teki 50 ağın tamamını `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. Pin eşlemeleri ve kutuplar da doğru. DRC'de bakır ihlali, bağlantısız eleman ya da şema farkı yok; ERC'de yalnız `lib_*` kayıtları var.

v5'te önceki raporun yeni bulgusu düzeltilmiş: GND kaplaması artık kart kenarından tam 1,0 mm içeride, lazer dosyasında da siyah kenar bandı görünüyor. Ama bu düzeltme için kaplamanın en ince yeri 1,0 mm'ye indirilmiş; bu, 1,5 mm kuralının altında ve README'nin kendi içinde çelişki yaratıyor.

Önceki raporun üç ÖNEMLİ konusu olduğu gibi duruyor: U2.3'ün GND adası yalnız tellerle bağlı, hoparlör akımı telden geçiyor, V12 yolu dolambaçlı. README bunları "açık konu" diye kabul ediyor.

**Karar: DÜZELTME GEREK.** Kritik bir elektrik hatası bulmadım.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v4 incelemesi)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | U2.3'ün GND adası yalnız T10/T11 telleriyle bağlı | **Düzeltilmedi.** Dolgu hâlâ 4 parça. 4. parça U2.3'ten (185,79; 36,95) başlıyor. README hâlâ "açık konu" diyor; T10 ve T11 "ZORUNLU" notuyla duruyor. | `.kicad_pcb` filled_polygon 41845 / 43137 / 43706 / 43851; `README.md` 5, 60–61 |
| 2 | GND kaplaması kenara ~0,1 mm'ye kadar geliyor | **Düzeltildi.** Kenar (30,30)–(215,126); kaplama sınırı (31,31)–(214,125), yani her yönde 1,0 mm. Dolgu da bu sınırın içinde kalıyor; örneğin üst kenarda y=31, sağda x=214. Lazer PNG'sinde bakır ile kenar çizgisi arasında siyah bant görünüyor. | `.kicad_pcb` 35112–35114, 41840–41843, 43134, 43141; `01-...LAZER..._1000dpi.png` |
| 3 | Hoparlör yolu telde | **Düzeltilmedi.** C25-Pad1 ağında 56,7 mm tel var (T1 38,5 + T5 18,2), TB2-Pin_1 ağında 37,6 mm (T2). | `ag_iz_genislikleri.tsv` 27, 55; `istatistik.json` |
| 4 | V12 dolambaçlı ve ince | **Düzeltilmedi.** V12 1,50–2,50 mm, toplam 160,3 mm. Değerler v4 ile aynı. | `ag_iz_genislikleri.tsv` 2 |
| 5a | README: D2 ortak delikli diye geçiyor | **Düzeltildi.** Listede yalnız R25.1, R25.2 ve R29.1 kalmış; `pedler.tsv`'deki 1,20 mm deliklerle tutuyor. | `README.md` 33–37; `pedler.tsv` 121–122, 129 |
| 5b | README: "tek tip genişlik" iddiası | **Düzeltildi.** Metin artık "tamamı değil: V12, GND, C25-Pad1, Q1-D'de dar geçişler var" diyor. | `README.md` 5 |
| 5c | README'de olmayan dosyalar geçiyor | **Düzeltilmedi.** `amfi_yeni.kicad_pro` ve `inceleme/RAPOR.md` hâlâ anılıyor; klasörde yoklar. | `README.md` 66, 69; klasör listesi |
| 6 | `alt_bakir_ustten.png` gerçek dolguyu göstermiyor | **Görünüşe göre düzeltildi.** Bakırsız alanlar `hepsi_ustten.png` ile aynı yerde (örneğin orta bölge ve U1 çevresi). Kenardaki ince boş şerit de görünüyor. Bunu yalnız gözle karşılaştırdım. | iki PNG |
| 7 | Teller çok ve uzun | **Aynı.** 12 tel, 19 düz parça, toplam 195,9 mm. | `istatistik.json` 17–18 |
| 8 | Dar halka | **Aynı.** En dar halka J2 R/RN'de 0,40 mm, U1/TR1/D2'de 0,47 mm; kural (≥0,35) sağlanıyor. | `pedler.tsv` 60–61, 67–68, 165–175 |
| 9–10 | Giriş yolu, DRC'de yok sayılan kontroller | **Aynı** (NOT düzeyi). | — |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **TDA2003'ün GND'si kartın geri kalanına yalnız T10 ve T11 telleriyle bağlı** (önceki #1, devam). C7 ve C2'nin eksi uçlarından U2.3'e bakır üzerinden kısa bir dönüş yolu yok. Bu, salınım ve uğultu riski demek. Tellerden biri lehimlenmezse güç katının GND'si tek tele kalır. | filled_polygon 43851 (U2.3 adası), 4 ayrı dolgu parçası; `istatistik.json` GND telleri | D1.K'den C7+/U2.5'e kısa ve kalın bir V12 yolu açın. Böylece U2.3, C1.2, C7.2, TB1.2 ve TB2.2 tek bir bakır adada buluşur. |
| 2 | **ÖNEMLİ** | **Hoparlör akımı hâlâ büyük ölçüde telden geçiyor** (önceki #3). U2.4 → T5 (18,2 mm) → R25.2 → T1 (38,5 mm) → C25+. Hoparlör tarafında da J2.TN → T2 (37,6 mm, 4 büküm) → TB2.1 var. | `istatistik.json`; `README.md` 51–52, 55 | U2, R25, C25 ve R27'yi yan yana toplayın; TB2'yi J2'nin yanına alın. |
| 3 | **ÖNEMLİ** | **V12 yolu dolambaçlı** (önceki #4). D1.K'den C1+'ya yaklaşık 160 mm ve en ince yeri 1,5 mm. Kural sağlanıyor, ama "tercihen ≥2 mm" tercihine ve README'deki "besleme hedefi 3,0 mm" ifadesine uymuyor. | `ag_iz_genislikleri.tsv` 2; `README.md` 23 | #1 ile birlikte çözün. |
| 4 | KÜÇÜK (yeni) | **Kaplamanın en ince yeri 1,0 mm'ye indirilmiş** (`min_thickness 1`). Alt yüz iz kuralı ≥1,5 mm. Örnek: MH1 (36,36) ve MH2 (209,36) çevresinde GND şeridi kenar sınırı (y=31) ile MH pedinin 0,8 mm boşluğu (y≈32,0) arasında, yani yaklaşık 1,0 mm genişlikte. MH3 ve sağ kenar için de aynı hesap geçerli. README bu şeritlerin kenar şeritlerini ana kaplamaya bağladığını söylüyor. Asitte ya da eğelerken kopabilirler. | `.kicad_pcb` 41834; MH1 şeridi 43123 (y 31,9995), MH2 şeridi 43634; `pedler.tsv` 74–76; `README.md` 5 | MH pedlerini küçültün ya da GND'ye bağlayın (o zaman şerit gerekmez), ya da MH'leri kenardan biraz içeri alın. Böylece en ince yer ≥1,5 mm olur. |
| 5 | KÜÇÜK | **README kendi içinde ve dosyalarla çelişiyor:** (a) 24. satır "en ince şerit 1,5 mm, termal kol yok" diyor; 5. satır ve kart ise 1,0 mm. (b) `amfi_yeni.kicad_pro` ve `inceleme/RAPOR.md` klasörde yok. | `README.md` 5, 24, 66, 69; `.kicad_pcb` 41834 | README'yi güncelleyin. |
| 6 | KÜÇÜK | **Teller hâlâ 12 adet, toplam 195,9 mm.** En uzunları T1 38,5, T2 37,6, T3 26,4 mm. Elle kontrol ettiğim kadarıyla hiçbiri gövdenin ya da başka bir pedin üstünden geçmiyor ve teller birbirini kesmiyor (bkz. Doğru bulunanlar). | `istatistik.json` | #1 ve #2 için yapılacak yerleşim değişikliğiyle azaltın. |
| 7 | NOT | **LED (D2) ve Q1'de kutup işareti bakırda yok.** D2'nin iki pedi de oval, Q1'in üç pedi de yuvarlak. Serigrafi basılmayacağı için yön yalnız yerleşim PDF'inden okunabilir. | `pedler.tsv` 60–61, 84–86; `README.md` 17 | Montajda `04-ustten-yerlesim.pdf` kullanın; isterseniz D2'nin katot pedini kare yapın. |
| 8 | NOT | **M3 pullar GND'ye köprü kurabilir.** MH pedleri (Ø6,4) ağsız bakır ve GND kaplamasından 0,8 mm uzakta. Alt yüzde büyük bir pul (Ø>8 mm) kullanılırsa kasa GND'ye bağlanır. | `pedler.tsv` 74–78 | Standart Ø7 pul kullanın ya da MH'yi bilinçli olarak GND yapın. |
| 9 | NOT | Giriş katı (J1 → R5 → Q1, x 40–55) güç katından uzak. TDA2003'ün giriş ağı (C21-Pad1) 94,3 mm ve kartı çapraz geçiyor. | `ag_iz_genislikleri.tsv` 23 | Uğultu olursa önce #1'i düzeltin. |
| 10 | NOT | DRC'de 208 kaydın hepsi serigrafi (`silk_*`) türünde. Yok sayılan kontroller arasında `lib_footprint_mismatch` (ortak delikler nedeniyle, gerekçeli) ve `track_not_centered_on_via` var. ERC'deki 122 kaydın hepsi `lib_*` türünde. | `drc.json` 5–39; `erc.json` | Bilgi amaçlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını karşılaştırdım (`netlist.net` 5313–6478 ile `pedler.tsv`). GND'de 36 düğüm var, `pedler.tsv`'de de 36 GND pedi; liste birebir aynı. J2.RN boşta. İstenen parçaların hepsi tümüyle kontrol edildi: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1.
- **LM386:** 1 = R8.1, 2 = GND, 3 = P2/R7/RV1.2, 4 = GND, 5 = C14+/R9, 6 = /V2, 7 = C12+, 8 = C11.2. Ped 1 yuvarlatılmış kare.
- **TDA2003:** 1 = C22+, 2 = R25.1/R26.1, 3 = GND, 4 = C25+/R25.2/R27.1, 5 = /V12. Aynı sıradaki pedler arası boşluk 1,0 mm (3,4 aralık − 2,4 ped).
- **Q1:** Şemada G_1, S_2, D_3; ayak izinde aynı ped numaraları. Ortadaki S pedi 2,54 mm geride. Pedler arası boşluk 3,59 − 2,5 = 1,09 mm.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'in hepsinde + ucu (ped 1) DC olarak yüksek tarafta. Küçük elektrolitlerde bacak aralığı 3,5 mm (ayak izi dosyası ve ped konumları).
- **Diyotlar:** D1'de K (ped 1, kare) = /V12, A = P5. D2'de ped 1 = K → GND, ped 2 = A → R3.
- **Besleme sırası:** TB1.1 → F1 (2,0 mm) → P4 (3,0 mm) … P5 → D1.A (3,0 mm).
- **Teller:** Bütün uçlar aynı ağda. Elle hesapladığım mesafeler:
  - T1, C1 ve C25 gövdelerinden en az ~2,5 mm uzakta.
  - T5, U2'nin yasak bölgesi (x ≤ 191) ile C7 gövdesinin dışında.
  - T4, R10.1'e (farklı ağ) 0,98 mm.
  - T2, D2 pedlerine 1,26 mm.
  - T6 ve T12 arasında yaklaşık 2 mm var, kesişmiyorlar.
  - DRC'nin 0 bakır ihlali de bunu destekliyor.
- **Kenar:** Kaplama ve pedler kenardan en az 1 mm içeride. Tek istisna J2.S (0,2 mm), kurala uygun.
- **Ön panel sırası:** J1 → RV4 → RV1 → P1 (SW1) → RV2 → RV3 → J2 → D2; güç anahtarı pedleri P4/P5 sağda (`pedler.tsv` x değerleri).
- **Lazer dosyası:** Aynalı (yazı ters okunuyor) ve negatif; 50 mm cetvel var; kenarda siyah bant görünüyor.

## 5. Doğrulanamayanlar

- **1,0 mm şeritlerin bağlantıdaki rolü:** Kenar şeritlerinden biri koparsa hangi GND pedinin kaplamadan ayrılacağını hesaplayamadım; elimde poligon analizi yapacak araç yoktu.
- **`parca-gorselleri/`:** Klasörde yok. Jak, anahtar ve soğutucu ölçüleri kontrol edilemedi; TDA2003'ün soğutucusunun sığıp sığmadığı da (U2 pedleri üst kenardan ~3,8 mm içeride) belirsiz.
- **BF245B'nin gerçek bacak sırası:** Veri sayfası klasörde yok; README'deki montaj uyarısı mevcut.
- **PDF dosyaları, `.drl`, `sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesiyle doğruladım.