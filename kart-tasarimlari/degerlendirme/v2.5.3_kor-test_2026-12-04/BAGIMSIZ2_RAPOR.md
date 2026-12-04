# Bağımsız elektriksel inceleme: kartA / kartB / kartC (12 V gitar amfisi, tek yüzlü B.Cu)

Tarih: 2026-12-04. Kapsam: yalnız elektriksel ve sayısal karşılaştırma (GOREV.txt). Orijinal kart dosyalarına dokunulmadı.
Bütün hesaplar `kopya/` altındaki kopyalarda yapıldı. Bu kopyaların zone dolguları `kicad-cli --refill-zones` ile yenilendi;
dolgu alanları orijinallerle aynı çıktı.

---

## 0. Kısa sonuç

* **Üç kartın şeması, netlisti ve bileşen yerleşimi aynı.** Farklar küçük:
  * **B:** üç ek üst yüz GND teli var (G10–G11, G12–G13, G14–G15). R33'ün değeri "0R" yerine "Tel köprü Ø0,8" yazıyor. Q1-D izinde 2 mm'lik bir kayma var.
  * **C:** A'dan tek farkı, C6'nın (100 nF) GND padinin dökmeye termal yerine **tam (solid)** bağlanması.
* **Üç kartta da ortak, belirleyici bir topoloji var.** U2'nin (TDA2003) GND pini, TB1−/TB2− klemenslerine yalnız ~130 mm'lik, U biçimli dar bir GND şeridiyle bağlı.
  * A ve C'de TB2− → U2 GND direnci **32 mΩ**, B'de teller sayesinde **8 mΩ**.
  * Şeridin olumlu bir yanı var: TB1/TB2 ile U2 arasındaki besleme ve hoparlör akımı sinyal toprağına hiç uğramıyor.
  * Asıl sorun, **C1 (2200 µF) depo kondansatörünün** U2'den 38 mm uzakta, kartın ortasında olması. C1 üzerinden dönen akım, ton katı / volüm / TDA geri besleme toprağı ile LM386 toprağı arasından geçiyor.
    * A ve C'de **11,5 mV/A** hata bindiriyor.
    * B'de **2,5 mV/A**.
    * Bu farkın neredeyse tamamını tek bir tel, **G14–G15** sağlıyor.
* **Giriş katı (J1, Q1, TR1, RV4, LM386) üç kartta da güç akımlarından tamamen yalıtılmış.** Bütün senaryolarda hata 0,0 µV/A çıktı. Bunun nedeni şu: giriş adası ana GND'ye yalnız R32 (0R) ile tek noktadan bağlı, bu yüzden güç akımları oraya giremiyor. R32 zorunlu; çıkarılırsa J1/R6/TR1/RV4 adası kopar.
* **Farkların pratikteki anlamı:**
  * **Çıkış gücü:** ≤0,07 dB fark, duyulmaz.
  * **Osilasyon (ortak empedans yoluyla):** hiçbir kartta risk yok. Döngü kazancı A'da ≤ −26 dB, B'de ≤ −39 dB.
  * **Uğultu:** yalnız regülesiz ya da lineer bir adaptörle (100 Hz şarj darbeleri) anlamlı olabilir. Orada A/C, B'ye göre ~13 dB daha kötü.
  * **TDA2003 HF kararlılığı:** üç kartın ortak zayıflığı. C6 U2'den 24 mm iz uzakta; şemadaki "C6/C7: TDA 5. bacağın yanına" notuna uyulmamış. Bu zayıflığı hiçbir tel tam olarak çözmüyor.
* **Önerim (tek):** **Kart B dosyasıyla üret.** Üst yüze yalnız **G14–G15** telini tak; G10–G11 ve G12–G13 padleri boş kalsın. Zorunlu R32 ve R33 ile toplam **3 köprü** olur.
  * Ek olarak lehim yüzünde, U2'nin 3. ve 5. bacakları arasına doğrudan **100 nF MLCC** lehimle. Bu tel gerektirmiyor.
  * Ayrıntı ve gerekçe §7'de.

---

## 1. Yöntem ve betikler

Bütün betikler `betikler/` altında, çıktıları `cikti/` altında.

| Betik | İşlev |
|---|---|
| `dokum.py` | Footprint, ped–net, iz, zone dökümü (`cikti/dokum_*.txt`, `fp_*.txt`, `trk_*.txt`) |
| `padbag.py` | GND padlerinin zone bağlantı tipi (`cikti/padbag_*.txt`) |
| `iz_yollari.py` | Güç izlerinde ped→ped yolu: Dijkstra, T-bağlantıları dahil. Uzunluk, direnç ve polyline momenti (`cikti/iz_*.json`, `iz_ozet.txt`) |
| `gnd_cozucu.py` | GND dökmesi + GND padleri için 2B direnç ağı. Saf Python, Jacobi ön koşullu CG. Pedler eşpotansiyel düğüm sayıldı. Teller ve R32 direnç olarak eklendi. 1 A kaynak→hedef senaryoları, akım haritası (`cikti/gnd_*.json`, `cikti/resim/harita_*.png`) |
| `analiz.py` | Döngü alanları, GND direnci, mV/A tabloları (`cikti/analiz.md`) |
| `tel_varyant.py` | B'den tel çıkarma varyantları (`cikti/tel_varyant.md`) |

**Varsayımlar:**
* Bakır 35 µm, ρ = 1,72·10⁻⁸ Ω·m, yani R□ = 0,49 mΩ.
* Izgara 0,5 mm. 0,25 mm ile çapraz kontrol: A/S1 32,10 → 31,37 mΩ, B/S1 7,97 → 8,16 mΩ, yani ±%2,5.
* 0R direnç 10 mΩ kabul edildi.
* Teller 0,5 mm², boy = ped arası + 4 mm, artı 0,6 mΩ lehim.

**Döngü alanı tanımı:** "etkin alan = manyetik moment / I", yani ½∮ r × I dl / I.
* Düzlemdeki dağınık dönüş akımı çözümden alındı. İleri yol iz polylinelarından, IC içi ve hoparlör kablosu düz çizgi olarak alındı.
* Bu alan, uzak alan manyetik yayılım ve alım için doğru ölçüdür.
* Tablodaki L değerleri ise eşdeğer daire halkası formülüyle verilmiş **kaba** tahminlerdir (±%50). 8 biçimli döngülerde alan birbirini götürebilir (bkz. B "poz. C1" = 10 mm²).

DRC: üç kopyada da 0 ihlal, 0 bağlantısız ped, şema eşleşmesi tamam.

---

## 2. Üç kart arasındaki bütün farklar

| Öğe | A | B | C |
|---|---|---|---|
| Şema / netlist / .kicad_pro | aynı | aynı | aynı (pro'da yalnız `"netlist": "./"` satırı farklı) |
| .kicad_dru | temel | J1/J2 kuralı daraltılmış; pot sırası ve zone kenar istisnaları eklenmiş (yalnız DRC, bakıra etkisi yok) | A ile aynı |
| Footprint konumları | — | A ile aynı + G10…G15 | A ile aynı |
| **Üst yüz GND telleri** | yok | G10(172,0;50,2)–G11(196,8;50,2) 24,8 mm; G12(161,2;48,2)–G13(179,2;48,2) 18 mm; G14(136,4;32,2)–G15(136,4;51,8) 19,6 mm. Padler dökmeye solid | yok |
| R32 (GND–GND köprü, 63,4–73,6; 110,6) | 0R | 0R | 0R |
| R33 (çıkış netini V12 izinin üstünden atlatır) | "0R" | "Tel köprü Ø0,8" (aynı footprint, yalnız değer alanı) | "0R" |
| İzler | 241 | 240: Q1-D izi (52,46;87,34)→(54,62;89,5) yerine (54,5;89,38) başlangıçlı; elektriksel önemi yok | A ile **birebir aynı** |
| C6.2 (GND) zone bağlantısı | termal | termal | **solid** |
| GND dolgu alanı | 9728 mm² | 9573 mm² (G padleri + açıklık) | 9745 mm² |
| Solid bağlı GND pedleri | C5.2, TB1.2, U2.3 | aynı + G10…G15 | aynı + C6.2 |

**Köprü sayısı:**
* A ve C'de 2 (R32, R33). İkisi de zorunlu:
  * R32, giriş GND adasını (476 mm²: J1.S/TN, R6.2, TR1.2/3, RV4.1/2) ana GND'ye bağlayan tek eleman.
  * R33, çıkışı V12 izinin üstünden geçiriyor.
* B'de 5.

---

## 3. Ortak topoloji (üç kart için de geçerli)

* **U2 GND cebi.** U2.3, kendi 1. bacağının izi (U2+ → C22) ile çıkış izi (R33 → R27 → C25) arasındaki dar bir GND kanalında duruyor.
  * TB1−/TB2−'ye giden yol bu kanaldan y ≈ 103 mm'ye kadar iniyor, x ≈ 190–196 mm'deki ikinci kanaldan geri çıkıyor. Toplam ~130 mm'lik U biçimli bir şerit (`cikti/resim/harita_A_S1.png`).
  * U2 cebi, kartın ana GND gövdesine C24/C23 tarafından bağlanıyor.
* **Hoparlör sıcak yolu çok uzun.** U2.4 → R33 → C25 (50 mm) → J2.T (19 mm) → J2.TN → TB2.1 (**100 mm**), toplam iz ≈ 175 mm, ≈ 41 mΩ.
  * Kulaklık jakı ön kenarda olduğu için çıkış kartın altına inip geri dönüyor. Üç kartta aynı.
* **Feedback (R25) U2.4 tarafından alınıyor.** Yani iz ve GND dirençleri geri besleme döngüsünün dışında; çıkışa yalnız seri direnç olarak etki ediyor.
* **Besleme yolu:** TB1+ → F1 → P4 → SW2 (panel) → P5 → D1 → V12 → C6 → U2.5 → … → C1/C7 (U2.5'ten 66 mm / ~80 mm).
  * Depo kondansatörleri C1/C7, U2'den uzakta ve sinyal katlarının ortasında.
* **Dekuplaj:** C6 (100 nF) U2.5'e **24 mm** izle bağlı. Şema notu "C6/C7: TDA 5. bacağın yanına" üç kartta da karşılanmıyor.

---

## 4. TDA2003 (U2) güç katı – sayısal sonuçlar

### 4.1 GND bakır direnci (1 A, ped→ped, 2B çözüm)

| Yol | A mΩ | B mΩ | C mΩ |
|---|---|---|---|
| S1: TB2− → U2.3 (hoparlör dönüşü, negatif yarı periyot) | **32,10** | **7,97** | 31,68 |
| S2: TB2− → TB1− (pozitif yarı, akım adaptörden) | 1,91 | 2,08 | 1,91 |
| S2b: TB2− → C1− (pozitif yarı, akım C1'den) | **57,4** | **10,0** | 57,0 |
| S3: U2.3 → TB1− (besleme dönüşü) | 34,0 | 10,0 | 33,6 |
| S3b: U2.3 → C1− | 26,3 | 5,3 | 26,3 |
| S4: U2.3 → C6− (100 nF dekuplaj) | 4,13 | 3,74 | 3,94 |
| S5: C24− → U2.3 (Zobel) | 15,7 | 3,0 | 15,7 |

**Endüktans (kaba):** bu tür dar şeritlerde kısmi endüktans ~0,7–1 nH/mm.
* A/C'deki 130 mm'lik U2↔TB şeridi ≈ 90–130 nH. Ancak gidiş ve dönüş kanalları yan yana olduğu için döngü endüktansı bunun çok altında (aşağıdaki tablo).
* C'deki solid C6 padi yalnız 0,19 mΩ kazandırıyor; pratikte sıfır.

### 4.2 Döngüler

Etkin alan (mm²), kaba L (nH), toplam iz uzunluğu (mm), toplam R (iz + GND, mΩ):

| Döngü | A | B | C |
|---|---|---|---|
| Hoparlör, negatif yarı (U2.4→…→TB2→GND→U2.3) | 581 / 58 / 207 / 73 | **961** / 80 / 207 / 49 | 581 / 58 / 207 / 73 |
| Hoparlör, pozitif yarı, C1 kaynaklı | 1010 / 82 / 278 / 114 | 10* / – / 278 / 67 | 1010 / 82 / 278 / 114 |
| Hoparlör, pozitif yarı, adaptör kaynaklı (SW2 kabloları düz) | 490 / 52 / 357 / 70 | 494 / 52 / 357 / 70 | 490 / 52 / 357 / 70 |
| Besleme (TB1→…→U2.5 / U2.3→GND→TB1) | 97 / 17 / 154 / 61 | **474** / 51 / 154 / 37 | 97 / 17 / 154 / 61 |
| **Dekuplaj 100 nF C6** | 76 / 15 / 33 / 9,5 | 29 / 7 / 33 / 9,2 | 76 / 15 / 33 / 9,3 |
| **Zobel R27/C24** | 358 / 42 / 56 / 22 | 129 / 21 / 56 / 9 | 358 / 42 / 56 / 22 |

\* B'deki 10 mm², 8 biçimli bir döngüde alanların birbirini götürmesinden geliyor; L tahmini bu döngü için geçersiz.

**Yorum:**
* **Dekuplaj döngüsü üç kartta da uzun.** 33 mm iz + düzlem: A/C ≈ 15 nH, B ≈ 7 nH, buna V12 izinin kısmi endüktansı (~15–20 nH) ekleniyor. 100 nF ile birlikte öz rezonans A/C'de ~3–4 MHz, B'de ~4–5 MHz.
  * TDA2003 için "100 nF bacak dibinde" önerisine üçü de uymuyor; B biraz daha iyi.
* **Zobel döngüsü:** 1 MHz'te 42 nH ≈ 0,26 Ω, 21 nH ≈ 0,13 Ω (R27 = 1 Ω'a göre). İkisinde de Zobel etkili kalıyor; B'de etkinlik ~10 MHz'e kadar uzanıyor.
* **Hoparlör döngüleri** kartın yarısını dolaşıyor (100 mm'lik J2 sapması). Manyetik etkileri yine de ihmal edilebilir:
  * 1000 mm² kaynak, 130 mm uzaklıkta ~200 mm²'lik bir giriş döngüsüne karşılıklı endüktans M ≈ 10 pH bağlar.
  * 1,25 A / 5 kHz'te bu ≈ 0,4 µV eder. Hoparlör kablosunun kendisi bunun çok üstündedir.

---

## 5. Ortak empedans: güç akımlarının sinyal toprağına bindirdiği gerilim

Ölçütler:
* **e_ton** = V(RV3.1) − V(U1.4): LM386 toprağı ile ton katı / volüm toprağı arasındaki fark. Bu hata ton katı → volüm → U2 yoluna biner; tam volümde çıkışa ≈ 17,7× (R23/R24 bölücüsü 0,175 × TDA kazancı 101) olarak ulaşır.
* **e_TDA** = 0,175·V(RV3.1) + 0,825·V(R24.2) − V(C23.2): U2 + girişinin referansı ile geri besleme toprağı arasındaki fark. Çıkışa ×101 olarak ulaşır, volümden bağımsızdır.
* **ΔV_giriş:** J1.S, R6.2, TR1, RV4, RV1, U1.2/U1.4 ve diğer giriş pedleri arasındaki en büyük fark.

| Senaryo (1 A) | Ölçüt | A | B | C |
|---|---|---|---|---|
| S1 TB2→U2.3 (neg. yarı) | e_ton / e_TDA | 0 / 0 µV/A | 110 / 26 µV/A | 0 / 0 |
| S3 U2.3→TB1 (besleme DC) | e_ton / e_TDA | 0 / 0 | 110 / 26 µV/A | 0 / 0 |
| **S2b TB2→C1 (poz. yarı, C1 akımı; adaptör ripple akımı da aynı yoldan)** | **e_ton** | **11,5 mV/A** | **2,5 mV/A** | 11,5 mV/A |
| | e_TDA | 0,34 mV/A | 0,009 mV/A | 0,34 mV/A |
| S4 dekuplaj | e_ton | 0 | 0,014 mV/A | 0 |
| S5 Zobel | e_ton / e_TDA | 1,5 / 0,34 mV/A | 0,12 / 0,03 mV/A | 1,5 / 0,34 |
| Bütün senaryolar | ΔV_giriş (J1/Q1/LM386) | **0,0** | **0,0** | **0,0** |

Not: C3.2/C8.2 (V2 dekuplajları) S2b'de 0,97 mV/A (A) ve 0,18 mV/A (B) kayıyor. Bu yalnız LM386'nın besleme bastırmasına girer; ihmal edilebilir.

### Sayısal anlam

Örnek: 4 Ω yük, tepe çıkış akımı ~1,25 A, pozitif yarı periyot akımının k = 0,5–1 kadarı C1'den geliyor (≳1 kHz'te C1 adaptör hattından düşük empedanslı).

| Etki | A / C | B |
|---|---|---|
| Döngü kazancı T_ton = 17,7·e_ton·k / 4 Ω (tam volüm) | 0,025–0,05 (−32…−26 dB) | 0,006–0,011 (−45…−39 dB) |
| Döngü kazancı T_TDA | ≤ 0,009 | ≤ 0,0002 |

* **Osilasyon (ortak empedans yoluyla): hiçbir kartta yok.** |T| ≪ 1 ve hata LM386 kazancından sonra giriyor.
* Hata yalnız pozitif yarı periyotta etkili; bu da ≈ T düzeyinde, %1–2 mertebesinde ikinci harmonik demek. Volümle orantılı. Bir gitar amfisinde tam volümde zaten kırpma olacağı için pratikte duyulması zor.
* **Uğultu (yalnız lineer veya regülesiz adaptörde).** C1'e giden 100 Hz şarj akımı aynı S2b yolundan geçiyor. ~0,5 A'lik harmonik akım varsayımıyla:

| Volüm | A / C | B |
|---|---|---|
| Tam volüm (e_ton) | ≈ 100 mV hoparlörde | ≈ 22 mV |
| Volüm sıfır (e_TDA) | ≈ 17 mV | ≈ 0,5 mV |

  * Sessiz odada 17–100 mV duyulabilir; fark ~13 dB.
  * İyi regüleli bir SMPS adaptörde ripple akımı ses bandında çok küçük olur; o zaman fark pratikte kaybolur.
* **Çıkış gücü.** Hoparlör yolundaki seri direnç:

| Kart | Seri direnç | 4 Ω'da kayıp |
|---|---|---|
| A / C | 83 mΩ (iz 41 + GND 32 + 0R 10) | −0,18 dB (%4 güç) |
| B | 49 mΩ | −0,11 dB |

  * Fark 0,07 dB; duyulamaz. Sönümleme faktörü de pratikte değişmiyor.
* **Besleme DC düşümü** (U2.3→TB1): ~0,5 A ortalama akımda A 17 mV, B 5 mV. Önemsiz.

---

## 6. Teller tek tek: fayda ölçülebilir mi, bir şeyi bozuyor mu?

Teller B'nin bakırında tek tek çıkarılarak yeniden çözüldü (`cikti/tel_varyant.md`).

| Varyant | S1 mΩ | S2b mΩ | S5 mΩ | e_ton (S2b) mV/A | e_TDA (S2b) µV/A | Hop. neg. alan mm² | Dekuplaj alan mm² | Zobel alan mm² |
|---|---|---|---|---|---|---|---|---|
| A (telsiz) | 32,1 | 57,4 | 15,7 | 11,55 | 339 | 581 | 76 | 358 |
| B, yalnız G14–G15 | 31,9 | 48,0 | 15,4 | **3,99** | 339 | 581 | 76 | 358 |
| B − G10/G11 (G12 + G14) | 31,9 | 36,2 | 3,2 | 2,64 | 36 | 581 | 76 | 93 |
| B − G12/G13 (G10 + G14) | 14,1 | 10,1 | 10,7 | 2,64 | 35 | **1140** | 7 | 71 |
| B − G14/G15 (G10 + G12) | 8,0 | 18,8 | 3,0 | 10,08 | 9 | 961 | 29 | 129 |
| B (3 tel) | 8,0 | 10,0 | 3,0 | 2,53 | 9 | **961** | 29 | 129 |

**G14–G15 (C1/C7 dönüşü, x = 136,4):** en değerli tel.
* e_ton'u tek başına 11,5'tan 4,0 mV/A'e indiriyor (−9 dB); diğer iki telin üstüne eklendiğinde 10,1'den 2,5'a (−12 dB).
* Hiçbir döngüyü büyütmüyor. Telsiz kart bu açıdan **yeterli değil**, ama fark yalnız lineer adaptör uğultusunda ya da tam volüm distorsiyonunda hissedilir.

**G12–G13 (U2 cebi → C24 tarafı ana gövde):**
* e_TDA'yı ~10 kat azaltıyor (339 → 36 µV/A). Bu, volüm sıfırdayken duyulan uğultuyu etkiler.
* Zobel GND direncini 15,7'den 3,2 mΩ'a, Zobel alanını 358'den 93 mm²'ye indiriyor.
* Hoparlör dönüş direncine katkısı yok.
* Ölçülebilir fayda var ama küçük. Telsiz kart Zobel/kararlılık açısından da muhtemelen yeterli.

**G10–G11 (C24/R27 cebi → TB1 tarafı, üç izin üstünden geçiyor):**
* TB2→U2 direncini 32'den ~8–14 mΩ'a indiriyor (0,07 dB güç). Dekuplaj alanını 76'dan 29 mm²'ye indiriyor.
* **Ama döngüleri bozuyor.** A'da dönüş şeridi çıkış izinin yanından geçtiği için alan küçük kalıyordu. Tel bu yolu kısa devre ediyor:
  * hoparlör negatif yarı döngüsü 581 → 961 mm² (G12 yokken 1140 mm²),
  * besleme döngüsü 97 → 474 mm².
* Dönüş akımı artık gidiş yolunu izlemiyor. Ayrıca S1/S3 akımının bir kısmı ana gövdeden geçmeye başlıyor: e_ton'da 0'dan 110 µV/A'e çıkan küçük bir **kötüleşme** var (A'da 0'dı).
* Bu etkilerin hepsi pratikte ihmal edilebilir: manyetik bağlaşım nV düzeyinde, 110 µV/A ise tam volümde bile T ≈ −46 dB. Yine de "her tel iyileştirir" varsayımının doğru olmadığını gösteriyor.

**R33:** A/C'deki 0R (~10 mΩ) ile B'deki Ø0,8 tel (0,35 mΩ) arasındaki fark ~0,02 dB. Yalnız 0R kullanılacaksa katalog akım sınırı TDA tepe akımını (~1,3–1,5 A) karşılamalı; 0207 0R tipik 2–3 A.

**R32:** zorunlu. Sıfır güç akımı taşıyor; giriş adasının tek noktadan bağlanmasını sağladığı için iyi bir çözüm.

**C (solid C6):** S4'te yalnız 0,19 mΩ kazanç; ölçülemez düzeyde. Buna karşılık C6.2'nin elle lehimlenmesini zorlaştırıyor (büyük dökmeye solid ped ısı çeker). A'ya göre net olarak dezavantajlı.

---

## 7. Sonuç ve tek öneri

**Elektriksel sıralama:** B > A ≈ C (C, A ile elektriksel olarak aynı; lehim açısından biraz kötü).

**Farkların pratik anlamı:**
* Kararlılık / osilasyon: ortak empedans yoluyla risk üç kartta da yok. HF kararlılık riskinin kaynağı (C6'nın uzaklığı, Zobel, uzun çıkış izi) üç kartta ortak.
* Çıkış gücü: duyulamaz (0,07 dB).
* Uğultu: lineer veya regülesiz adaptörle A/C ~13 dB daha kötü ve duyulabilir düzeyde olabilir. İyi bir SMPS adaptörle fark ihmal edilebilir.
* Gürültü (giriş katı): üç kartta da güç akımı bindirmesi sıfır, fark yok.

### Öneri: Kart B dosyasını üret, yalnız G14–G15 telini tak

G10–G11 ve G12–G13 padleri boş kalsın. Solid bağlı oldukları için boş kalmaları zararsız. Toplam üst yüz köprüsü: R32, R33, G14–G15 = **3**. Kart A için ise yeni delik ve ped gerekirdi, o yüzden B dosyası kullanılmalı.
* Bu tek tel, B'nin asıl ölçülebilir kazancını (e_ton 11,5 → 4,0 mV/A, uğultuda ~−9 dB) getiriyor.
* Hiçbir döngüyü büyütmüyor.
* Diğer iki telin ek faydası (0,07 dB güç, e_TDA, Zobel R) pratikte duyulmaz düzeyde. G10–G11 ise iki döngüyü büyütüyor.

### Küçük ek değişiklikler (bakır değiştirmeden veya çok az değiştirerek)

1. **100 nF MLCC'yi doğrudan U2'nin 5. ve 3. bacaklarına, lehim yüzünde lehimle** (bacak dibinde, <5 mm döngü). C6 yerinde kalabilir.
   * Dekuplaj döngüsünü 76 mm² / 33 mm'den birkaç mm²'ye indirir.
   * HF kararlılık için hiçbir telden daha etkilidir ve tel gerektirmez. Şema notunu ("TDA 5. bacağın yanına") da karşılar.
2. Üretimden sonra osilasyon belirtisi görülürse:
   * Belirtiler: TDA ısınması, boşta akım artışı, skopta MHz salınım, kısık sesli "cızırtı".
   * İlk çare: **G12–G13 telini sonradan tak.** Zobel GND direncini 15,7 → 3 mΩ, alanını 358 → ~93 mm² indirir; padler zaten hazır.
3. Lineer veya regülesiz adaptör kullanılacaksa uğultu kalırsa ikinci aday da G12–G13 (e_TDA'yı 10× azaltır). Daha iyisi regüleli bir SMPS adaptör kullanmak.
4. Bir sonraki revizyon için (bakır değişikliği): C1/C7'yi (veya en az bir 470–1000 µF'ı) U2.5–U2.3'ün yanına almak, hem e_ton sorununu hem dekuplaj ve döngü sorunlarını telsiz çözer. Kulaklık jakı yüzünden oluşan 100 mm'lik hoparlör sapması ise yalnız güç kaybı (~25 mΩ) ve döngü alanı yaratıyor; öncelikli değil.

---

## 8. Sınırlar

* 2B DC/düşük frekans direnç modeli kullanıldı. Deri etkisi, 3B tel yüksekliği ve bileşen bacakları yok sayıldı. L değerleri kaba.
* Çözüm doğruluğu ızgara açısından ±%2–3. Asıl belirsizlik varsayımlarda: C1'in akım payı k, adaptör tipi, 0R direnci.
* TDA kazancı (101) ve R23/R24 ağırlıkları şema değerlerinden. Ton katının frekansa bağlı aktarımı hesaba katılmadı; tam volüm, en kötü durum alındı.
* "A + yalnız G14–G15" ve diğer varyantlar B'nin bakırında çözüldü. B'nin dolgusu A'dan biraz farklı, ama telsiz B ≈ A (S1 31,9 ve 32,1 mΩ).
* Akım haritaları: `cikti/resim/harita_A_S1.png`, `harita_B_S1.png`, `harita_A_S3.png`, `harita_B_S3.png`. Log ölçek; sarı = yüksek akım yoğunluğu.
