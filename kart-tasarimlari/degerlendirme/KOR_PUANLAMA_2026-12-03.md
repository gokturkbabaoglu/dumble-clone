# 12 V Gitar Amfisi: 13 Kart Tasarımının Teknik İncelemesi ve Puanlaması

**Tarih:** 2026-12-03
**İncelenen:** `kart01` … `kart13` (KiCad 10 projeleri, `amfi_yeni.*`)
**Yöntem:** Orijinal dosyalara dokunulmadı. Tüm analizler geçici bir kopya üzerinde KiCad 10.0.8 `kicad-cli` (DRC, şema eşleme, SVG çıktısı) ve `pcbnew` Python API'siyle yapıldı.

---

## 1. Özet ve sonuç sıralaması

| Sıra | Kart | Elektriksel (40) | Montaj (30) | Lazer üretim (30) | **Toplam (100)** | Durum |
|---|---|---|---|---|---|---|
| 1 | **kart02** | 35.2 | 25.1 | 22.2 | **82.4** | Üretilebilir. Kenardaki izler düzeltilmeli |
| 2 | kart08 | 31.4 | 26.1 | 22.4 | **79.8** | Üretilebilir. U2 dekuplajı zayıf, kenar izleri sorunlu |
| 3 | kart10 | 29.8 | 16.0 | 23.3 | **69.1** | Üretilebilir |
| 4 | kart03 | 29.8 | 15.5 | 23.2 | **68.5** | Üretilebilir (kart10 ile neredeyse aynı) |
| 5 | kart13 | 25.2 | 18.3 | 23.2 | **66.7** | Üretilebilir. Zobel ağı U2'den çok uzak |
| 6 | kart12 | 25.0 | 18.3 | 21.3 | **64.6** | Üretilebilir. kart13'ün kaplaması kenara taşan hâli |
| 7 | kart05 | 28.7 | 17.0 | 18.4 | **64.1** | Üretilebilir. Kart büyük |
| 8 | kart01 | 29.1 | 17.2 | 17.3 | **63.6** | Üretilebilir. JFET gate hattı köprü telinde |
| 9 | kart09 | 28.2 | 15.2 | 18.4 | **61.8** | Üretilebilir |
| 10 | kart11 | 28.7 | 14.2 | 17.8 | **60.7** | Üretilebilir. En çok köprü teli bunda |
| 11 | kart06 | 21.6 | 16.6 | 23.6 | 61.8 | ⛔ **Eksik bağlantı** (ton yığını kopuk) |
| 12 | kart07 | 19.9 | 18.0 | 22.9 | 60.8 | ⛔ **Eksik bağlantı** (ses yolu kopuk, GND bölünmüş) |
| 13 | kart04 | 13.6 | 18.4 | 26.3 | 58.3 | ⛔ **Yönlendirmesi bitmemiş** (11 açık bağlantı) |

**Eleme kuralı:** Bağlantısı eksik olan kartlar (04, 06, 07) bu hâliyle çalışan bir amfi olmaz. Bu yüzden ham puanları ne olursa olsun tamamlanmış kartların arkasına sıralandı. kart06'nın ham puanı kart09 ile aynı (61.8), kart07'ninki kart11'den biraz yüksek. Ama ikisi de kopuk olduğu için bu farklar sıralamayı değiştirmiyor.

**Önerim:** Önce küçük düzeltmeleri yapın (bkz. §7), sonra **kart02**'yi üretin. Gerçekten tek yüzlü bir tasarım: üst yüzde iz ya da via yok, sadece iki tel köprü ve üç kısa GND teli var. GND pad'leri termal rölyefli, TDA2003'ün Zobel ve dekuplaj elemanları çipe en yakın olan kart bu. Lazerle kazınacak alan küçük ve kart 10×20 cm plakete sığıyor. Tek ciddi kusuru pot sırasının altındaki izlerin kart kenarına 0,2 mm kadar yaklaşması. Kartı elle keserken bu izler zarar görebilir.

---

## 2. Ortak devre (şema) değerlendirmesi

13 kartta şema tektir. Sadece iki varyant var:

| Varyant | Kartlar | Fark |
|---|---|---|
| A (85 eleman) | 01, 03, 05, 06, 07, 09, 10, 11, 12, 13 | J1'in kesici (TN) ucu, opsiyonel **JP1 "sus"** köprüsü üzerinden GND'ye gider |
| B (84 eleman) | 02, 04, 08 | J1 TN doğrudan GND'ye bağlı (jak boşken giriş kısa devre, yani sessiz) |

Elektriksel olarak iki varyant eşdeğer. B, girişin her zaman susturulduğu standart çözüm. Bu fark puana yansıtılmadı.

Devre zinciri: BF245B tampon (Q1) → LM386 ön kat (U1, RV4 "Drive" + RV1 "Gain") → ISF ton yığınları (US↔UK, RV2) → Volume (RV3) → TDA2003 (U2) → 4 Ω hoparlör / kulaklık (J2). Besleme: TB1 → F1 1 A → güç anahtarı (P4/P5) → seri 1N5822 (ters polarite koruması) → V12. U1, R1 (100 Ω) + C3/C8/C4 ile filtrelenmiş V2 hattından beslenir.

Şemayla ilgili, tüm kartlara uyan mühendislik notları:
- **F1 = 1 A:** 12 V / 4 Ω'da TDA2003 ortalama 0,4–0,6 A çeker. Değer yeterli. Ama açılışta C1 (2200 µ) ve C7 (1000 µ) yüksek ani akım çekeceği için **gecikmeli (T) sigorta** kullanın.
- **TDA2003:** 4 Ω'da yaklaşık 5–6 W verir ve soğutucu şarttır. Tüm kartlarda U2 dik TO-220 olarak üst kenara yakın (9–13,5 mm) duruyor. Soğutucu yerleşimi için hepsi benzer ve yeterli.
- **Zobel ağı (R27 1 Ω + C24 100 n):** TDA2003 veri sayfası bu ağın çıkış pinine **mümkün olduğunca yakın** konmasını ister. Ağ uzaklaştıkça yüksek frekansta osilasyon riski artar. Kartlar arasındaki en önemli elektriksel fark bu (bkz. §4).
- **1N5822 seri diyot:** Yaklaşık 0,4 V kayıp getirir, bu kabul edilebilir. Ters polariteye karşı iyi bir koruma.

---

## 3. Kriterler ve ağırlıklar

Puanlar 0–10 arası verildi, sonra ağırlıkla çarpılıp 100 üzerinden toplandı.

### A. Elektriksel (40 puan)
| Kod | Kriter | Ağırlık | Neye bakıldı |
|---|---|---|---|
| A1 | Bağlantı bütünlüğü / şemaya uygunluk | 12 | Zone'lar yeniden doldurularak DRC, açık bağlantılar, şema ↔ PCB eşlemesi |
| A2 | Güç katı (TDA2003) yerleşimi | 10 | R27/C24 Zobel mesafesi, U2 pin 5'e en yakın 100 nF, geri besleme (R25/R26/C23) mesafeleri |
| A3 | Giriş / ön kat gürültü bağışıklığı | 8 | 1 MΩ'luk Q1 gate hattının uzunluğu, hassas hatların köprü teline (anten) çıkması, LM386 dekuplajı |
| A4 | Toprak ve akım taşıma | 6 | GND kaplamasının bütünlüğü, güç/hoparlör izlerinin genişliği |
| A5 | Kural uyumu ve tasarım dürüstlüğü | 4 | Tek tip kuralla (0,8 mm boşluk / 1,0 mm kenar) gerçek ihlaller, DRU istisnaları |

### B. Montaj rahatlığı (30 puan)
| Kod | Kriter | Ağırlık | Neye bakıldı |
|---|---|---|---|
| B1 | Köprü teli sayısı, uzunluğu, büküm sayısı | 10 | Üst yüz iz zincirleri, 0R köprüler, GND telleri |
| B2 | Lehimlenebilirlik (termal rölyef) | 7 | GND pad'lerin kaplamaya termal ya da tam (solid) bağlantısı |
| B3 | Yerleşim ferahlığı, kart alanı | 5 | Kart alanı, eleman yoğunluğu |
| B4 | Pad sağlamlığı ve okunabilirlik | 4 | Teardrop dolguları, serigrafi çakışmaları |
| B5 | Harici kablo bağlantıları | 4 | TB1/TB2 ve P1–P5 telleme noktalarının kenara yakınlığı ve gruplanması |

### C. Creality Falcon 2 40 W ile evde üretim (30 puan)
| Kod | Kriter | Ağırlık | Neye bakıldı |
|---|---|---|---|
| C1 | Lazerle kazınacak alan | 8 | B.Cu'da bakırsız alan (cm²). Boya/toner kazıma süresini ve aşındırıcı tüketimini belirler |
| C2 | Plaket boyutu | 6 | Piyasada yaygın 10×20 cm plakete sığma |
| C3 | Kenar payı (elle kesim güvenliği) | 6 | Bakırın kart kenarına en yakın mesafesi |
| C4 | Aşındırma toleransı | 5 | Gerçek en küçük boşluk, kaplamada ince şerit (min_thickness), teardrop |
| C5 | Delme yükü | 5 | Toplam delik sayısı, farklı matkap çapı sayısı |

> **Lazer süreci hakkında not:** Falcon 2 40 W bir diyot lazerdir. 35 µm bakırı doğrudan kesemez/buharlaştıramaz. FR4'ü kesmeye de çalışılmamalı: cam elyaf ve epoksi zehirli duman çıkarır, kenar kömürleşir. Gerçekçi ev süreci şöyle: bakıra mat siyah boya (ya da toner) → lazerle **bakır olmayacak** bölgelerdeki boyayı kazıma → FeCl₃ veya sodyum persülfatla aşındırma → matkapla delme → testere veya maket bıçağıyla çizip kırarak kesim. Bu yüzden tek yüzlülük, kazınacak alan, plaket ölçüsü, kenar payı ve delik sayısı belirleyici. Bütün kartlar tek yüzlü (bakır sadece B.Cu'da), dolayısıyla iki yüz hizalama sorunu hiçbirinde yok. B.Cu çizimi lehim yüzünden bakılarak aktarılacağı için, lazer yazılımına verilirken üstten görünüşe göre **aynalanmalıdır**.

---

## 4. Ölçüm özetleri

### 4.1 Kart geometrisi, DRC ve üretim verileri

| Kart | Ölçü (mm) | Alan (cm²) | DRC açık bağl.* | Köprü (adet / toplam mm) | Via (tel deliği) | Toplam delik | Kazınacak alan (cm²) | GND pad bağlantısı | Teardrop |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 185,1×116,6 | 216 | 0 | 13 / 158 | 24 | 203 | 70,0 | solid | yok |
| 02 | 178,1×98,3 | 175 | 0 | 2 tel köprü + 3 GND teli | 0 | 187 | 38,3 | **termal** | yok |
| 03 | 185,1×96,1 | 178 | 0 | 17 / 206 | 27 | 206 | 42,3 | solid | var |
| 04 | 186,6×88,6 | 165 | **11** | 9 / 94 | 18 | 195 | 35,0 | solid | yok |
| 05 | 185,1×116,1 | 215 | 0 | 16 / 162 | 32 | 211 | 64,1 | solid | var |
| 06 | 185,1×96,1 | 178 | **1** | 15 / 143 | 29 | 208 | 45,1 | solid | var |
| 07 | 185,1×96,1 | 178 | **2** | 13 / 125 | 25 | 204 | 51,6 | solid | var |
| 08 | 178,1×98,3 | 175 | 0 | 2 (0R) | 0 | 181 | 36,7 | **termal** | yok |
| 09 | 185,1×116,6 | 216 | 0 | 17 / 193 | 34 | 213 | 63,1 | solid | yok |
| 10 | 185,1×96,1 | 178 | 0 | 16 / 202 | 25 | 204 | 42,3 | solid | var |
| 11 | 185,1×116,6 | 216 | 0 | 19 / 232 | 37 | 216 | 67,8 | solid | yok |
| 12 | 185,1×96,1 | 178 | 0 | 12 / 196 | 21 | 200 | 50,4 | solid | var |
| 13 | 185,1×96,1 | 178 | 0 | 12 / 196 | 21 | 200 | 47,8 | solid | var |

\* Zone'lar yeniden doldurulduktan sonra, her kartın kendi kural dosyasıyla. Şema ↔ PCB eşlemesinde 13 kartta da fark çıkmadı.

### 4.2 Elektriksel yerleşim ölçümleri (pad merkezleri arası, mm)

| Kart | R27→U2 çıkış | C24 GND→U2 GND | En yakın 100 nF→U2 V+ | R26→U2 pin 2 | Q1 gate hattı uzunluğu | Hassas hatta köprü teli | U1 V+→en yakın V2 kondansatörü |
|---|---|---|---|---|---|---|---|
| 01 | 35,0 | 54,2 | 14,1 | 22,9 | 25 | **Q1-G (gate)**, RV2 çıkışı, LM386 girişi, BYPASS | 7,5 |
| 02 | **18,0** | **10,1** | 15,6 | 24,7 | **12** | yok | 24,4 |
| 03 | 34,7 | 11,1 | 29,6 | 17,7 | 38 | RV2 çıkışı (49 mm, 5 büküm), U2+ girişi, ton düğümleri | 22,3 |
| 04 | 22,0 | 35,9 | 61,8 | 28,6 | 12 | RV2 çıkışı, LM386 girişi | 22,9 |
| 05 | 43,2 | 38,5 | 17,0 | 24,5 | 67 | RV2 çıkışı, LM386 girişi | 22,4 |
| 06 | 43,0 | 33,2 | 14,7 | 16,7 | 28 | Gain pot girişi, ton düğümleri | 25,4 |
| 07 | 31,1 | 30,0 | **11,9** | 15,8 | 24 | LM386 girişi | 17,9 |
| 08 | **18,0** | **10,1** | **61,6** | 24,7 | **12** | yok | 24,4 |
| 09 | 43,2 | 38,5 | 17,0 | 24,5 | 64 | Gain pot girişi, LM386 pin 8 | 22,4 |
| 10 | 34,7 | 11,1 | 29,6 | 17,7 | 38 | 03 ile aynı | 22,3 |
| 11 | 41,9 | 33,0 | 16,5 | 30,4 | 60 | Q1 drain (2 adet), V2 (2), BYPASS, Gain girişi, ton düğümleri | 8,4 |
| 12 | **67,8** | **74,0** | 11,9 | 13,2 | 38 | **U2− (geri besleme)**, ton düğümleri (R13, R19), hoparlör çıkışı (38 mm) | 22,3 |
| 13 | **67,8** | **74,0** | 11,9 | 13,2 | 38 | 12 ile aynı | 22,3 |

### 4.3 Tek tip kuralla gerçek ihlaller (0,8 mm boşluk / 1,0 mm kenar)

Bütün kartlarda iki durum ortak ve kasıtlı, puan düşürmedi: J2 jakının S pad'i ön panel için kenara 0,2 mm mesafede, TDA2003'ün çapraz pad'leri arası 0,76 mm. Bunların dışında kalan ihlaller:

| Kart | Gerçek ihlal / dikkat |
|---|---|
| 01, 05, 06, 07, 11 | Hoparlör hattı J2'nin boşta duran RN pad'ine 0,34–0,59 mm. RN bağlantısız olduğu için köprü oluşsa da zararsız |
| 02 | **Pot sırası altında RV2 çıkışı ve Gain girişi izleri kart kenarına 0,2 mm** (DRU'da "bilinçli istisna" olarak açılmış). GND kaplaması kenara 0,5 mm |
| 08 | 02 ile aynı izler kenara 0,2 mm, ayrıca **GND kaplaması da kenara 0,2 mm** |
| 03, 10 | LM386 pin 8 ↔ BYPASS izi **0,60 mm**, LED izi ↔ GND 0,60 mm. **Kendi DRU'larında gizleniyor** (aşağıya bakın) |
| 12, 13 | U1 pin 1 ↔ GND izi 0,60 mm, pin 8 ↔ BYPASS 0,60 mm, TR1 ↔ GND 0,65 mm, üç ayrı yerde 0,77–0,80 mm. **Gizleniyor.** Ayrıca kart12'de GND kaplaması kenara **0,1 mm** |
| 09 | Hoparlör hattı J2 RN pad'ine **0,20 mm**. Aşındırmada köprü oluşabilir, RN boşta olduğu için zararsız |

> ⚠️ **DRU maskeleme bulgusu:** kart03, 10, 12 ve 13'ün `amfi_yeni.kicad_dru` dosyasının sonunda `(rule "Termal kol" (constraint min_resolved_spokes (min 1)))` kuralı var. KiCad 10.0.8'de bu kural varken DRC, aynı dosyadaki 0,8 mm genel boşluk kuralının yakalaması gereken ihlalleri **raporlamıyor**. Kural silindiğinde 3–6 gerçek boşluk ihlali ortaya çıkıyor. Bu dört kartın "DRC temiz" görünmesi yanıltıcı. 0,6 mm boşluk lazer + aşındırma için hâlâ üretilebilir, yani kart bundan bozulmaz. Ama tasarım kurallarının güvenilirliği açısından puan düşürüldü (A5).

---

## 5. Kart kart değerlendirme

### kart02: 82.4 (1.)
- **Artılar:** Gerçek tek yüz: üst yüz izi ve via yok. Köprüler iki eleman ayağı (R32 GND, R33 "tel köprü Ø0,8" hoparlör çıkışında) ve üç kısa GND teli (G10–G15). Zobel (R27 18 mm, C24 GND'si U2 GND'sine 10 mm) ve U2 dekuplajı (C6, 15,6 mm) en iyi grupta. Q1 gate hattı 12 mm ile en kısa. GND pad'leri termal rölyefli, bu yüzden 30–40 W havyayla rahat lehimlenir. TB1/TB2 sağ üst kenarda, U2'nin yanında. P1–P5 tek sırada. Kazınacak alan küçük (38 cm²). En az delikli ikinci kart.
- **Eksiler:** RV2 çıkışı ve Gain girişi izleri pot sırasının altında kart kenarına 0,2 mm mesafede. Kesimde ya da zımparada bu izler kolayca kopar ve yüksek empedanslı oldukları için gövdeye yakınlık parazit riski de taşır. Kart 98,3 mm yüksekliğinde, yani 100 mm plakette her yanda sadece yaklaşık 0,85 mm pay kalıyor. Teardrop yok.

### kart08: 79.8 (2.)
- kart02'nin önceki hâli: yerleşim ve izler büyük ölçüde aynı, GND telleri yok.
- **Fark:** U2'nin V+ pinine yakın 100 nF **yok**. C6 61,6 mm uzakta, en yakın elektrolitik C7 52 mm'de. TDA2003 için bu ciddi bir HF kararlılık zayıflığı. GND kaplaması da kenara 0,2 mm'ye kadar geliyor. R32/R33 "0R" olarak tanımlı. R33 hoparlör akımı taşıdığı için 0R direnç yerine **tel** kullanılmalı.
- Montaj ve üretim açısından en kolay kart: 2 köprü, 181 delik.

### kart10: 69.1 (3.) / kart03: 68.5 (4.)
- Bakır neredeyse birebir aynı. kart03'te hoparlör hattında bir köprü fazla.
- **Artılar:** 185×96 mm ile 10×20 cm plakete sığıyor. Kazınacak alan küçük (42 cm²), teardrop var. C24'ün GND'si U2'ye yakın (11 mm).
- **Eksiler:** 16–17 köprü, toplam yaklaşık 200 mm tel. RV2 çıkışı 5 büküm ve 49 mm'lik bir köprü telinde, TDA2003 girişi (U2+) de bir köprüde. 100 nF U2'den 30 mm uzakta. GND pad'leri solid. DRU maskeleme sorunu ve 0,6 mm'lik gerçek boşluk ihlalleri var.

### kart13: 66.7 (5.) / kart12: 64.6 (6.)
- Bakır izleri birebir aynı. Fark kaplamada: kart13'te GND kaplaması kenardan 1 mm içeri çekilmiş (min_thickness 1,0), kart12'de kaplama kenara 0,1 mm'ye kadar geliyor.
- **Artılar:** 10×20 plakete sığıyor. 100 nF U2'ye çok yakın (11,9 mm). Köprü sayısı orta (12). TB1 kenarda.
- **Eksiler:** **Zobel ağı U2'den 68–76 mm uzakta.** Bu kartlardaki en kötü değer, osilasyon riski var. TDA2003 geri besleme düğümü (U2−), hoparlör çıkışı (38 mm) ve yüksek empedanslı ton yığını düğümleri köprü tellerinde. V12 ve hoparlör izleri yer yer 1,5 mm'ye iniyor. DRU maskeleme sorunu var. kart12'de ayrıca bu kural kaldırılıp zone yeniden doldurulduğunda 3 açık bağlantı oluşuyor, yani kart12'nin bağlantı bütünlüğü bu kurala bağımlı.

### kart05: 64.1 (7.)
- 185×116 mm büyük bir kart, 10×20 plakete sığmıyor. Kazınacak alan 64 cm².
- Köprülerin çoğu kısa GND bağlantıları (16 adet). Hassas hat köprüsü az, teardrop var.
- Q1 gate hattı 67 mm (en uzun). Zobel 43 mm uzakta.

### kart01: 63.6 (8.)
- Büyük kart (116 mm), kazınacak alan en büyük (70 cm²). İki ayrı via çapı var (0,9 ve 1,3 mm).
- **JFET gate hattı (1 MΩ) 16 mm'lik bir köprü telinde.** Bu en hassas düğüm ve üst yüzde serbest tel olarak şebeke uğultusunu toplar. LM386 V2 dekuplajı iyi (7,5 mm).

### kart09: 61.8 (9.)
- kart05'in kardeşi: aynı büyük ölçü, 17 köprü. Gain pot girişi ve LM386 pin 8 köprü telinde. Q1 gate hattı 64 mm.
- Hoparlör hattı J2 RN pad'ine 0,2 mm (zararsız ama aşındırmada köprüleşebilir).

### kart11: 60.7 (10.)
- 19 köprü, toplam 232 mm (en fazla), 216 delik (en fazla). Q1 drain, V2, BYPASS ve ton düğümleri tellerde. Büyük kart.
- Artısı: LM386 dekuplajı iyi, GND kaplaması bütün.

### kart06: ⛔ bağlantı eksik (ham puan 61.8)
- **R19 pin 2 ile R20/RV2 arasında iz yok.** R19 tarafında sadece boşa çıkan bir teardrop poligonu var. UK ton yığını kopuk. Tel ile tamamlanabilir ama bu hâliyle hatalı.
- Bunun dışında 10×20 plakete sığan, teardrop'lu, orta düzey bir kart.

### kart07: ⛔ bağlantı eksik (ham puan 60.8)
- **RV2 (ISF) pin 2 ile RV3 (Volume) pin 3 arasında hiç iz yok.** Ton çıkışı ses kontrolüne ulaşmıyor, yani amfi ses vermez. Ayrıca **GND kaplaması iki parçaya bölünmüş** ve birbirine bağlanmıyor.

### kart04: ⛔ yönlendirmesi bitmemiş (ham puan 58.3)
- 11 açık bağlantı: TB1 ↔ F1 (besleme girişi), TB2 ↔ J2 (hoparlör), U2 V+ (iki iz), U2−, U1 V+, J2 R/S, C10, RV3 ↔ R23. GND kaplaması da bölünmüş. Üretim puanının yüksek olması (en küçük kart, en az kazıma) bir şey ifade etmiyor, çünkü yarım bir tasarım.

---

## 6. Detaylı puan tablosu (0–10, ağırlıklar parantez içinde)

| Kart | A1 (12) | A2 (10) | A3 (8) | A4 (6) | A5 (4) | B1 (10) | B2 (7) | B3 (5) | B4 (4) | B5 (4) | C1 (8) | C2 (6) | C3 (6) | C4 (5) | C5 (5) | **Toplam** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kart01 | 10 | 5.5 | 5 | 8 | 7 | 6 | 4 | 8 | 6 | 5 | 4.0 | 5 | 7 | 7 | 6.8 | 63.6 |
| kart02 | 10 | 9 | 8.5 | 9 | 5 | 9 | 9 | 7.5 | 6 | 9 | 9.4 | 8.5 | 3 | 7 | 8.5 | **82.4** |
| kart03 | 10 | 6.5 | 6 | 7.5 | 5 | 4 | 4 | 7 | 8 | 5 | 8.7 | 9 | 7 | 6.5 | 6.8 | 68.5 |
| kart04 | 0 | 4 | 7.5 | 2 | 6 | 7 | 4 | 6 | 5 | 9 | 10 | 9.5 | 8.5 | 7 | 8 | 58.3 |
| kart05 | 10 | 5 | 5.5 | 7.5 | 7 | 5 | 4 | 8 | 8 | 5 | 5.0 | 5 | 7 | 8 | 6.3 | 64.1 |
| kart06 | 3 | 5.5 | 6.5 | 7.5 | 7 | 5.5 | 4 | 7 | 7 | 5 | 8.3 | 9 | 7 | 8 | 6.8 | 61.8 |
| kart07 | 2 | 6.5 | 7.5 | 4 | 6.5 | 6.5 | 4 | 7 | 8 | 5 | 7.2 | 9 | 7 | 8 | 7 | 60.8 |
| kart08 | 10 | 6 | 8.5 | 8 | 4.5 | 10 | 9 | 7.5 | 6 | 9 | 9.7 | 8.5 | 2.5 | 7 | 9 | 79.8 |
| kart09 | 10 | 5 | 5 | 8 | 6 | 4 | 4 | 8 | 6 | 5 | 5.2 | 5 | 8 | 6.5 | 6.3 | 61.8 |
| kart10 | 10 | 6.5 | 6 | 7.5 | 5 | 4.5 | 4 | 7 | 8 | 5 | 8.7 | 9 | 7 | 6.5 | 7 | 69.1 |
| kart11 | 10 | 5.5 | 4.5 | 8 | 7 | 3 | 4 | 8 | 6 | 5 | 4.4 | 5 | 8 | 7 | 6 | 60.7 |
| kart12 | 10 | 3.5 | 5 | 6.5 | 4 | 6 | 4 | 7 | 8 | 7 | 7.4 | 9 | 5 | 6.5 | 7.5 | 64.6 |
| kart13 | 10 | 3.5 | 5 | 6.5 | 4.5 | 6 | 4 | 7 | 8 | 7 | 7.8 | 9 | 8 | 6 | 7.5 | 66.7 |

C1 puanı ölçülen kazınacak alandan doğrusal olarak hesaplandı: 35 cm² = 10 puan, 70 cm² = 4 puan. Diğer puanlar §4'teki ölçümlere dayanan mühendislik yargısıdır.

---

## 7. Öneriler

**kart02'yi üretmeden önce (kopyada) yapılacaklar:**
1. Pot sırası altındaki RV2 çıkışı ve Gain girişi izlerini kenardan en az 1 mm içeri alın. Bu mümkün değilse kartı kesin ölçüde kesip kenarı zımparalamamaya dikkat edin.
2. 98,3 mm yüksekliği 96 mm civarına indirmek (kart03/13'teki gibi) 10×20 plakette kesim payı bırakır.
3. R33 (hoparlör çıkışı köprüsü) için Ø0,8 mm bakır tel kullanın, 0R direnç kullanmayın.
4. İsteğe bağlı: pad'lere teardrop ekleyin (KiCad: *Edit → Edit Teardrops*). Elle delmede pad kalkmasını azaltır.

**Lazer süreci için genel ipuçları:**
- B.Cu ve Edge.Cuts'ı birlikte, **aynalanmış** SVG/DXF olarak dışa aktarın. Boyayı kazıyacağınız için çizimin **negatifi** gerekir: lazer bakır olmayacak alanları tarayacak. İnce, eşit bir mat siyah boya katında birkaç düşük güçlü geçiş, tek bir yüksek güçlü geçişten daha temiz sonuç verir. Önce küçük bir test parçası deneyin.
- Kartların bir kısmında User.Comments katmanında "50 mm – kumpasla ölç" ölçeği var. Bu ölçeği de kazıyıp kumpasla ölçerek lazerin ölçek doğruluğunu kontrol edin. Delikler bundan sonra hizalanacak.
- Delme: kart02'de 0,8 / 1,0 / 1,1 / 1,15 / 1,2 / 1,3 / 1,6 / 2,3 / 3,2 mm olmak üzere 9 çap var. Pratikte 0,8, 1,0, 1,3 ve 3,2 mm matkaplarla (1,1–1,2 → 1,3; 1,6 → 1,5–1,6; 2,3 → 2,5) hepsi delinebilir.
- Kartın dış hattını lazerle kesmeyin. Testere ya da çiz-kır yöntemiyle kesin.

**Diğer kartlar için:**
- kart06 / 07 / 04: Önce eksik bağlantıları tamamlayın. kart07 için bölünmüş GND'yi birleştirin. Sonra yeniden değerlendirilebilirler.
- kart12 / 13: Zobel ağını (R27, C24) U2 pin 4–pin 3 arasına, 15 mm altına taşıyın.
- kart03 / 10 / 12 / 13: DRU'daki "Termal kol" kuralını çıkarıp DRC'yi yeniden çalıştırın ve 0,6 mm'lik ihlalleri düzeltin.
- kart01: Q1 gate hattını köprü telinden çıkarıp B.Cu'da kısa bir ize alın.

---

*Analiz için kullanılan geçici kopyalar ve betikler `/tmp/claude-1000/s/833389828825/scratchpad/` altındadır. Orijinal `kart01…kart13` klasörlerinde hiçbir dosya değiştirilmedi.*
