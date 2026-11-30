# v13 PCB inceleme raporu (2. tur): 12 V gitar amfisi, tek yüzlü kart

## 1. Özet ve karar

Netlist ile kart uyuşuyor; pin eşlemeleri ve kutuplar doğru. DRC'deki 209 uyarının hepsi serigrafi uyarısı, ERC'deki uyarıların hepsi kütüphane uyarısı. Önceki rapordan Q1 G/S/D etiketi düzeltilmiş. Hoparlör teli T3 ve TB1→C7 GND hattı da düzeltilmiş. Geri kalan düzeltmeler ya yarım ya da yok:

- **Yeni ve en önemli bulgu:** TDA2003 toprağı (U2.3, C6, C23) ana dönüş noktasına (C7.2, TB1.2) kısa yoldan bağlı değil. Arayı /V12 izi kesiyor. Dönüş akımı ~110–140 mm dolanıyor ve bu yol ses ayarı sonrası sinyal bölgesinden geçiyor.
- **TB2.2→TB1.2 hoparlör dönüşü hâlâ baştan sona 2,0 mm.** README "sığan parçalar 2,5" diyor; tek bir parça bile 2,5 değil.
- **Kalın kablo yanlış tele konmuş.** T16 kalın kablo, ama seri bağlı ve daha fazla akım taşıyan T4 hâlâ zil teli.

**Genel karar: DÜZELTME GEREK**

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | Q1 G/S/D yazısı | **Düzeltildi** | Ayak izinde F.SilkS "G", "S", "D" (pcb 12981–13006). Q1 `(at 56 64 90)` ile döndürünce G (56,95/66,85) ped 1'in, D (56,95/56,07) ped 3'ün, S (50,46/61,46) ped 2'nin yanına düşüyor. `04-ustten-yerlesim.pdf` metninde "S Q1 D G" var. Not: serigrafi basılmadığı için yazı kartın üstünde değil, yalnız PDF'te. README satır 45'teki "kartta … yazar" ifadesi yanıltıcı. |
| 2 | Güç ve hoparlör telleri ince | **Kısmen** | T3 artık Ø3,2/1,3 delikli, 1,6 mm (pcb 34902–34922): düzeltilmiş. T16 da Ø3,2 (36101, 36117, 36133). Ama **T4** 1,0 mm, delikleri 2,6/0,9 (36109, 36125, 36141) ve T16 ile seri (bulgu 3). V2 telleri T6/T9 hâlâ zil teli (35358, 35366). |
| 3 | Ana GND 2,0 mm | **Kısmen** | TB1.2→C24.2→C7.2 2,5 mm (33885, 34403, 34234, 33741, 34063). U2.3→C23.2→C6.2 2,5 mm (33964, 34086, 34135, 34361, 34200). **TB2.2→TB1.2 zincirinin 7 parçası da 2,0 mm** (bulgu 2). U2.3↔C7.2 arasında iz yok (bulgu 1). |
| 4 | Hoparlör gidiş ve dönüşü ayrık | Düzeltilmedi | README satır 5'te "açık kalan (3)". Gidiş x≈200–201 (34926), dönüş x=189,36 (34112). |
| 5 | TDA2003 çevresi dağınık | Düzeltilmedi | Konumlar `pedler.tsv`'de: C22 (141/22), R24 (142,5–152,66/35), C21 (141,5–146,5/65,5), R27/C24 (189,5–204,5/52–53,5). U2 (182–189/15–19). |
| 6 | GND yıldız değil, ada telleri | Düzeltilmedi | T12–T15 hâlâ var (pcb 33621–33713). |
| 7 | Giriş katı yolları uzun | Düzeltilmedi | `ag_iz_genislikleri.tsv`: Q1-G 60,0 mm, C9-Pad2 74,1 mm, Q1-D 64,2 mm + 33 mm tel, U1-BYPASS 44,9 mm + 12,5 mm tel. |
| 8 | Tel sayısı 19 | Düzeltilmedi | `istatistik.json`: 19 tel, 232,4 mm, 37 delik. |
| 9 | Kaplamada 1,5 mm altı bölgeler | Düzeltilmedi | README satır 5'te "9 küçük bölge" diyor, satır 27'de hâlâ "kartta 1,5 mm altında bakır yok" diyor. Çelişki duruyor. |
| 10 | Mükerrer ve üst üste izler | **Kısmen** | R8-Pad1 (35701–35722) ve Q1-S (35957–35988) temiz. U1.3→R7 çift paralel iz ve U1.5 çıkışındaki üçgen bindirme duruyor (bulgu 11). |
| 11 | F1.2 ile /V12 arası 0,80 mm | Düzeltilmedi | /V12 x=179,5518, 2,5 mm (36230), kenarı 178,30. F1.2 (175,5/73,5) Ø4, kenarı 177,50. Ara 0,80 mm. |
| 12 | Soğutucu kart dışına taşıyor | Yeniden kontrol edilmedi | `parca-gorselleri/` klasörü pakette yok. |
| 13 | Geri besleme kolu 2,0 mm | Hâlâ katılıyorum | U2.4→(187,319/11,6)→R25.2, 2,0 mm (34834–34899) |
| 14 | J2 R–RN arası dar | Kabul edilebilir | Beyan edilmiş istisna |
| 15 | ERC eksik çalışmış olabilir | Aynı | `erc.json` yalnız `lib_symbol_issues`. `netlist.net` satır 4: kaynak `deney/adim4/a1c/c64` |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** (gürültü/kararlılık, yeni) | **TDA2003 toprağı ana dönüşten /V12 iziyle kesilmiş.** /V12 izi kesintisiz bir hat oluşturuyor: D1.1 (179,5/49) → C7.1 (188/41) → C6.1 (193/35) → x=193 → U2.5. U2.5 ile U2.4 arası 0,7–0,8 mm; kaplama buradan geçemez. U2.4'ten C25.1'e ve R25'e giden izler hattın kuzey ucunu kapatıyor. Bu yüzden iki toprak bölgesi oluşuyor. Batıda U2.3, C6.2, C23.2 (geri besleme toprağı), C2.2, C1.2, R17.2 ve R24.2 var. Doğuda C7.2, C24.2, TB1.2 ve TB2.2 var. İkisi yalnız uzun bir yoldan birleşiyor: /V12'nin x≈179'daki güney kolunun batısından (178,94/49,6→179,55/91) R3 pedlerinin arasına kadar iniyor, oradan 2,0 mm izle (189,36 sütunu) TB1.2'ye çıkıyor. Ayrıca P4→F1.2 izi (y=75) ve F1.2–/V12 arasındaki 0,8 mm boşluk kaplamayı P4'ün batısına itiyor. Sonuç: TDA'nın besleme dönüşü ve hoparlör akımı ~110–140 mm dolaşıyor. Bu yol C20, R21, R22, R31, R29 ve C21'in, yani ses ayarı sonrası sinyal düğümlerinin çevresinden geçiyor. C7 (ana depo) da U2.3'e bu yoldan bağlı; uğultu ve salınım riski yüksek. | U2.3 bölgesinin tek izli çıkışı 2,0 mm ve ucu boşta: 34161→34030→33869, (178,5/42,70)'te bitiyor. /V12 hattı: 36206, 36174, 36262, 36270, 36166, 36238, 36158. Güney kolu: 36182, 36286, 36278, 36230, 36254. Dönüş: 34193, 33773, 34112, 33781. | U2'nin pin sırası sabit (5=/V12 doğuda, 3=GND ortada). Bu yüzden /V12 doğudan, GND güneybatıdan gelmeli. D1 ve C7'yi /V12 hattı U2.5'e doğu kenardan (x≈193) inecek, TB1.2→C7.2→U2.3 de batısından düz bir 2,5 mm hat olacak şekilde yerleştirin. Olmuyorsa U2.3/C6.2 ile C7.2 arasına /V12'yi aşan kalın bir GÜÇ TELİ koyun. |
| 2 | **ÖNEMLİ** | **Hoparlör dönüşü TB2.2→TB1.2 2,0 mm ve README yanlış.** README "yalnız sığan parçalar 2,5" diyor, ama zincirin 7 parçasının hepsi `width 2`. Ayrıca bu zincirdeki (181,8/98,5) düğümünden batıya bir dal ayrılıyor; R29.2, R31.2 ve C21.2 (TDA giriş süzgeci) toprakları hoparlör dönüş akımını paylaşıyor (önceki #4 sürüyor). | 33837, 33717, 33789, 34193, 33773, 34112, 33781 (hepsi 2,0). Batı dalı: 34104, 34038, 33901, 34079, 34306, 34371, 34314, 33733, 33909. `ag_iz_genislikleri.tsv` satır 7: GND 2,0–2,5. | TB2.2'den gidiş izine (x≈200) paralel ayrı bir 2,5 mm dönüş çekin ya da kalın kablo kullanın; C7.2'de bitsin. Sinyal toprağı dalını bu düğümden ayırın. README'yi düzeltin. |
| 3 | **ÖNEMLİ** | **Kalın kablo yanlış telde.** B.Cu'da (163/45)–(163/41,5) zaten 2,5 mm izle bağlı. T4 (181/45→163/45) ana /V12'yi C1, C2 ve R1 adasına bağlıyor. T16 (163/41,5→34,5) bu adanın içinde kalıyor ve yalnız C2/R1 akımını taşıyor. Yani T4'ün akımı her zaman T16'nınkinden fazla. Buna rağmen T16 kalın kablo, T4 1,0 mm zil teli. C1 (2200 µ) ana depo görevini bu ince tel üzerinden görüyor. Akım küçük olduğu için elektriksel risk düşük, ama yapılan düzeltme işe yaramıyor ve güç yolu kuralına uymuyor. | 36101 (T16, 1,6), 36109 (T4, 1,0), 36294 (B.Cu 2,5 köprü), 36125/36141 (2,6/0,9 delik). README satır 5 ve 58. | T4'ü kalın kablo yapın; T16 zil teli kalabilir ya da kaldırılabilir. Daha iyisi C1'i C7/D1 tarafına taşıyıp T4'ü tamamen kaldırmak. |
| 4 | ÖNEMLİ | **Hoparlör gidiş ve dönüş arası açık (döngü büyük).** Gidiş C25.2 (200/44)→(201/103,5) dikey yolu, dönüş x=189,36 sütunu. Aralarında ~11 mm var, ~40–60 mm boyunca. | 34926, 34112 | Bulgu 2'deki paralel dönüş iziyle birlikte çözülür. |
| 5 | ÖNEMLİ | **TDA2003 çevresi dağınık** (önceki #5): giriş kondansatörü, geri besleme ve Zobel ağı U2'den 25–45 mm uzakta. Zobel toprağı C24.2 de bulgu 1'deki doğu bölgesinde, U2.3'ten ayrı. | `pedler.tsv`: C22, R24, C21, R26, C23, R27, C24 | C22/R24/C21, R25/R26/C23 ve R27/C24'ü U2'nin dibine alın; topraklarını U2.3'e bağlayın. |
| 6 | ÖNEMLİ | **GND yıldız ya da kat kat değil**: 4 ada teli (T12–T15) var, ön kat toprakları zincir halinde bağlı (önceki #6). | 33621–33713 | Ön kat GND barası tek noktadan C7.2'ye gitsin. |
| 7 | ÖNEMLİ | **Giriş katı uzun** (önceki #7): Q1-G 60 mm (1 MΩ'luk yüksek empedanslı düğüm), JFET kaynağından RV4'e 74 mm, J1.T→R5 27 mm. | `ag_iz_genislikleri.tsv` satır 36, 33, 46 | R5/R6'yı Q1'in yanına alın; RV4 kolunu kısaltın. |
| 8 | ÖNEMLİ | **Tel sayısı 19** (hedef ≤ 8). Bunlardan 4 GND teli, 2 V2 teli, 2 /V12 teli, 2 Q1-D teli, 2 C21-Pad1 teli ve 2 C19-Pad1 teli yerleşimden kaynaklanıyor. | `istatistik.json` | 1, 5, 6 ve 7'deki yer değişiklikleriyle birlikte azaltın. |
| 9 | ÖNEMLİ (kural) | **Kaplamada 1,5 mm altı bölgeler** README'nin beyanıyla duruyor; README kendi içinde çelişkili. | README satır 5 ve 27. Zone `min_thickness 1.5` (pcb 39305). | Kaldırın; README'yi düzeltin. |
| 10 | KÜÇÜK | **V2 beslemesinin tamamı iki zil telinden geçiyor** (R1.2→T9→T6→C8.1). Kural V2 için 2,5 mm istiyor. Akım ~10 mA olduğu için elektriksel risk düşük. | 35454, 35366, 35470, 35358, 35446 | R1'i C8/U1 tarafına taşıyın. |
| 11 | KÜÇÜK | **Üst üste binen izler.** U1.3'ten R7'ye iki paralel 2 mm iz 1 mm aralıkla gidiyor (x=87,58 ve 88,58); ~10 mm boyunca yerel olarak ~3 mm bakır oluşuyor. U1.5 çıkışında segmentler üst üste biniyor ve bir üçgen oluşturuyor. İkisi de tek genişlik kuralına aykırı. | 34682+34658+34690 ile 34706+34634+34666; 35741, 35749, 35781, 35773 | Her biri için tek iz bırakın. |
| 12 | KÜÇÜK | **Sınırda boşluklar.** F1.2 ile /V12 arası 0,80 mm (sigortadan sonra, anahtar ve diyottan önce; köprü olursa ikisi de devre dışı kalır). TB1.1 izi ile /V12 arası 0,95 mm. T3'ün Ø3,2 deliği (182/103,5) ile GND izi arası 0,81 mm (hesap). | 36230, 34827, 34917, 33717 | /V12 güney kolunu ≥ 1 mm açın. |
| 13 | NOT | Görselde kaplamanın x≈86–115 mm bandında (U1 çıkışı, R9, R10, C13, ton girişi) büyük bir bakırsız alan var. Ada temizleme açık (`island_removal_mode 0`) olduğu için bu bölge silinmiş görünüyor. Kural ihlali değil, ama sinyal yolunun altında toprak yok. | `hepsi_ustten.png`, `alt_bakir_ustten.png`; pcb 39309 | Bulgu 6 ile birlikte ele alın. |
| 14 | NOT | RV3.1'de kilitli, 2,5 mm'lik bir GND parçası (148/121→144,12/115,18) bir yere bağlanmadan kaplamada bitiyor. Bir sinyal toprağında 2,5 mm olması kuralla tutarsız; zararsız. | 34053 | 2,0 yapın ya da silin. |
| 15 | NOT | Geri besleme kolu U2.4→R25 2,0 mm: **katılıyorum.** Akım ~5 V / 222 Ω ≈ 23 mA, hoparlör akımı taşımıyor, kenara 1,1 mm. | 34834–34899 | Değişiklik gerekmez. |
| 16 | NOT | ERC'deki tüm uyarılar `lib_symbol_issues`; netlist'in kaynağı deney kopyası. | `erc.json`; `netlist.net` satır 4 | Asıl şemayla karşılaştırın. |

## 4. Doğru bulunanlar

- **Netlist ↔ `pedler.tsv`:** 50 ağın hepsini düğüm düğüm karşılaştırdım (`netlist.net` 5340–6510). U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1 tümüyle doğru. GND'nin 36 düğümü ile /V12'nin 8 düğümü birebir uyuyor. J2.RN bağlantısız.
- **LM386:** 1=R8, 2=GND, 3=P2 (+IN), 4=GND, 5=OUT (C14), 6=/V2, 7=C12, 8=C11. Pin sırası saat yönünün tersine (alt sıra 1→4 soldan sağa, üst sıra 5→8 sağdan sola).
- **TDA2003:** 1=U2+, 2=U2−, 3=GND, 4=OUT (C25.1), 5=/V12. Tek pinler y=18,98'de, çift pinler y=15,28'de.
- **BF245B:** şemada 1=G, 2=S, 3=D; ayak izinde ped 1, 2, 3 aynı ağlarda; G/S/D etiketleri doğru pedlerin yanında.
- **Kutuplar:** C1, C7, C25, C3, C4, C5, C8, C9, C12, C14, C22 ve C23'ün + ucu (ped 1) doğru düğümde. D1 katodu (ped 1) /V12'de. D2 katodu (188,73) GND'de, solda.
- **Teller:** 19 telin hepsi tek parça ve yatay ya da dikey (`istatistik.json` koordinatları), en uzunu 22 mm. Koordinat aralıklarıyla kontrol ettim: birbirini kesen yok. T3, T4 ve T16'yı gövdelere karşı kontrol ettim: TB2 gövdesi y ≥ 106,18 (T3 y=103,5), C7 gövdesi x ≥ 183 (T4 deliği x ≤ 182,3), D1 gövdesi y ≥ ~46,4; değmiyorlar.
- **Sabit genişlik:** /V12, /V3, besleme girişi (TB1→F1→P4, P5→D1), C25-Pad2 ve TB2-Pin1 baştan sona 2,5 mm. /V2'nin U1.6'ya giren son parçası 2,0 mm (35430) ve uzun uçtan giriyor (iz ucu 58,28, ped merkezi 59,88). Diğer sinyal ağlarında en ince = en kalın = 2,0.
- **Oval pedler:** U1.1 (69,1), U1.3 (69,1), U1.5 (61,48), U1.6 (58,28) ve TR1.1 (iz ucu 46,1, ped merkezi 44,5) uzun uçtan giriyor.
- **Delikler:** 37 tel deliği var; dördü Ø3,2/1,3 (halka 0,95 mm), kalanı Ø2,6/0,9.
- **DRC:** 209 uyarının hepsi serigrafi uyarısı (`silk_overlap`, `silk_over_copper`, `silk_edge_clearance`). `unconnected_items` ve `schematic_parity` boş.
- **Ön panel sırası:** J1 (42) < RV4 (64) < RV1 (86) < RV2 (129) < RV3 (153) < J2 (175) < D2 (190).
- Kaplama dış sınırı kart kenarından 1 mm içeride (pcb 39313).

## 5. Doğrulanamayanlar

- Bulgu 1'deki dolanma yolunun kaplamadaki gerçek genişliği ve uzunluğu. Bölgelerin ayrık olduğu sonucuna izlerin geometrisinden vardım; dolgu çokgenini elle izlemedim.
- DRC çalışmadan önce kaplamanın yeniden doldurulup doldurulmadığı.
- 1,5 mm altındaki 9 bölgenin gerçek ölçüleri.
- Kalın kablonun yalıtımlı dış çapının çevredeki gövdelere uzaklığı.
- Lazer PDF'inin ölçeği.
- Asıl şemanın bu klasördekiyle aynı olup olmadığı.
- Elinizdeki BF245B'nin bacak sırası.
- Soğutucu ve jak ölçüleri: brifte geçen `parca-gorselleri/` klasörü pakette yok.