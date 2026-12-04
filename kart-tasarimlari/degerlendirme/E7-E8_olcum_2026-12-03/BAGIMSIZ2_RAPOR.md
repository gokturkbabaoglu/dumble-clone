# Bağımsız inceleme: 12 V gitar amfisi, kartA / kartB / kartC (tek yüz B.Cu)

Kapsam yalnızca elektriksel ve sayısal karşılaştırma. Kart dosyalarına dokunulmadı. DRC, kart kopyaları üzerinde (`calisma/kartX/`) çalıştırıldı. Bütün sayılar bu klasördeki betiklerle üretildi (bölüm 8).

---

## 0. Kısa sonuç

* **Üç kart arasındaki farklar küçük.**
  * **A ile C** yalnızca **C6'nın (100 nF, /V12–GND) yerinde** ayrışıyor.
  * **B**, A'ya üç adet üstten lehimli **GND teli** ekliyor (W1: G10–G11, W2: G12–G13, W3: G14–G15). Ayrıca kartın DRU kurallarını düzeltiyor: GND dolgusu kenardan 0,2 mm yerine 0,5 mm uzakta kalıyor.
  * Şematik ve netlist üç kartta da bayt bayt aynı. DRC: üç kartta 0 ihlal, 0 bağlantısız, 0 şematik uyumsuzluğu.
* **Elektriksel sıralama: B > A > C.**
  * B, GND dirençlerini 3–6 kat düşürüyor ve ortak empedans kuplajını yaklaşık 7 kat azaltıyor. Güç döngülerinin TDA2003 giriş döngüsüne manyetik kuplajını da yaklaşık 3 kat (Zobel'de 7 kat) azaltıyor.
  * **C en kötüsü.** C6'yı U2'den 87 mm uzağa taşıdığı için U2'nin yanında hiç HF dekuplajı kalmıyor: dekuplaj döngüsü yaklaşık 13 nH'den yaklaşık 110 nH'ye çıkıyor. Şematikteki "C6/C7: TDA 5. bacağın yanına" notuna da en çok aykırı olan kart bu.
* **Farkların pratikteki karşılığı:**
  * A ile B arasındaki bütün farklar ölçülebilir, ama bir gitar amfisinde **duyulur ya da kararlılığı belirleyici düzeyde değil**:
    * ortak empedans döngü kazancı en kötü %2,4 (A) ve %0,3 (B);
    * manyetik kuplaj döngü kazancı 20 kHz'de yaklaşık %8 (A) ve %2,5 (B);
    * çıkış gücü farkı yaklaşık 0,1 dB.
  * Tek duyulabilir aday, **regülesiz trafolu adaptörle** boşta 100 Hz uğultusu: ses kısıkken A/C yaklaşık 7 mV tepe, B yaklaşık 2 mV tepe. Regüleli SMPS adaptörde bu da ortadan kalkıyor.
  * C'nin dekuplaj eksikliği ise gerçek bir arıza moduna (TDA2003 HF osilasyonu) dokunduğu için **anlamlı**.
* **Teller:**
  * B'nin W1 teli, hoparlörün negatif yarım dalga döngüsünü 587 mm²'den 950 mm²'ye **büyütüyor**. Tek başına kullanılırsa, telsiz kartta sıfır olan bir ortak empedans kuplajı yaratıyor.
  * W2+W3 (W1'siz) ses kısıkken uğultuda A'dan bile kötü.
  * Yani teller ancak üçü birlikte tutarlı bir iyileşme veriyor. Tek tek bakıldığında bazıları bir şeyi düzeltirken başka bir şeyi bozuyor.
* **Tek öneri (tel maliyeti dahil): kartA'yı yap, iki küçük değişiklikle.**
  1. U2'nin 5. ve 3. pin pedleri arasına, bakır tarafa **100 nF X7R (1206 SMD, ya da kısa bacaklı seramik)** lehimle. Tel gerekmiyor, HF dekuplaj döngüsü yaklaşık 13 nH'den yaklaşık 3–5 nH'ye iniyor.
  2. B'deki DRU düzeltmesini A'ya uygulayıp dolguyu yenile (GND kenar boşluğu 0,5 mm).

  Tel sayısı 2'de kalıyor (R32, R33; bunlar üç kartta da zorunlu).

  *Koşullu istisna:* Amfi regülesiz trafolu bir adaptörle beslenecekse, ya da en düşük uğultu hedefleniyorsa, **B'yi üç teliyle birlikte** yap ve yine 1. maddedeki kondansatörü ekle. Tellerin alt kümelerini (yalnız W2+W3 gibi) **kullanma**. C'yi yapma; C6 A'daki yerine dönerse C zaten A ile aynı kart oluyor.

---

## 1. Üç kart arasındaki bütün farklar

| | kartA | kartB | kartC |
|---|---|---|---|
| Şematik, netlist | aynı (md5 eşit) | aynı | aynı |
| Footprint sayısı | 86 | 92 (+G10…G15) | 86 |
| Bakır iz (B.Cu) | 241 segment | 240 segment (Q1-D netinde, A'da üst üste binen iki segment tek segmente indirilmiş; aynı düğüm, mA akım, elektriksel etkisi yok) | A ile birebir aynı |
| C6 (100 nF, /V12–GND) | (192,6 ; 52,8): U2.5'ten **22 mm** iz | A ile aynı | (120,5 ; 38,8): C2'nin yanında, U2.5'ten **87,5 mm** iz. A'daki /V12 izi eski yerde pedsiz devam ediyor. |
| Üst yüz tel / köprü | R32 (0R, giriş GND adası ile ana GND arası), R33 (0R, U2 çıkışı /V12 izinin üstünden) → **2** | R32, R33 + **W1** G10(172; 50,2)–G11(196,8; 50,2) 24,8 mm, **W2** G12(161,2; 48,2)–G13(179,2; 48,2) 18 mm, **W3** G14(136,4; 32,2)–G15(136,4; 51,8) 19,6 mm → **5** | **2** (A ile aynı) |
| R33 değer alanı | "0R" | "Tel köprü Ø0,8" (yalnızca metin) | "0R" |
| GND dolgusu | 9728 mm², kenara **0,2 mm** | 9573 mm², kenara **0,5 mm** | 9733 mm², kenara 0,2 mm (C6'nın eski yeri dolguya katılmış) |
| DRU | J1/J2 "kenar 0,2 mm" kuralı `intersectsCourtyard` yüzünden **zone'u da** kapsıyor; büyük GND zone'u J1 avlusuyla kesiştiği için bütün kart kenarında 0,2 mm'ye iniyor | kural zone ve Edge.Cuts hariç tutularak düzeltilmiş; zone için 0,5 mm, pot sırası altı izler için ayrı istisna | A ile aynı |
| Serigrafi, User.Eco1 | – | "düz yüz →" yazısı, tel çizgileri ve etiketleri (elektriksel değil) | – |

Notlar:
* A ile C'nin dolgusu arasındaki fark yalnızca C6'nın eski ve yeni yerinde (yaklaşık 16–21 mm²). A ile B arasındaki fark yalnızca kart kenarındaki 0,3 mm'lik şeritler (155 mm²; sol kenar, alt kenar, sağ kenar x 206–211). "B'nin bakırı, tel footprint'leri olmadan" (B-telsiz) çözüldüğünde A'nın sonuçları %0,4 içinde tekrar ediyor. Yani B'nin kenar boşluğu değişikliği elektriksel olarak etkisiz, B'nin bütün elektriksel farkı tellerden geliyor.
* Kayıtlı zone dolgusu ile bellek içinde yeniden yapılan dolgu (pcbnew `ZONE_FILLER`) üç kartta da birebir aynı (fark 0,00 mm²). Analiz, kartlardaki gerçek bakırla yapıldı.
* GND bakırı **iki adadan** oluşuyor. Giriş katı adası (J1.S, J1.TN, R6, TR1, RV4; 545 mm²) ana GND'ye yalnızca R32 köprüsüyle, tek noktadan bağlanıyor. Bu iyi bir yıldız topraklama ve üç kartta da aynı.
* Pedlerin zone bağlantısı: U2.3, TB1.2, C5.2 ve B'deki G pedleri tam bağlantılı. Diğer bütün GND pedleri termal (1 mm boşluk, 1,5 mm kol).

---

## 2. TDA2003 (U2) güç katı

### 2.1 Bakırın yapısı (üç kartta ortak; sayılar h = 0,25 mm ızgaradan)

* **U2.3 (GND pini) çevresi:** U2.3, sol tarafta U2.1 → C22 → R24 izi (x ≈ 175,6) ile sağ tarafta U2.4 → R33 → R27 → C25 çıkış izi (x ≈ 181,5–182) arasında kalıyor. Ana düzleme, yaklaşık 40 mm boyunca **1,75–2,25 mm genişliğinde** bir GND kanalıyla bağlanıyor (y ≈ 50 → 88; raster ölçümü). Bu kanal tek başına yaklaşık 20 kare, yani yaklaşık 10 mΩ, ve yaklaşık 30–40 nH kısmi endüktans demek.
* **TB1.2 / TB2.2:** sağ üst köşede. Aralarında 3,1 mΩ var. U2'ye ise ancak V12 ve TB2 izleri arasındaki ikinci bir dar şerit (x ≈ 189–192, y ≈ 42 → 88) üzerinden aşağı inip geri çıkarak ulaşıyorlar.
* **C1 (2200 µ) ve C7 (1000 µ):** üstte, y = 38,8'deki /V12 izinin üstünde kalan bir şeritte. GND bağlantıları x < 120'deki sol bölge üzerinden dolaşıyor. U2.5'e iz uzunluğu 64,5 mm (C1) ve 78 mm (C7).

### 2.2 GND iki-uç dirençleri (U2.3 pinine, mΩ; 35 µm Cu, 20 °C, R□ = 0,491 mΩ)

| terminal | A | B | C |
|---|---|---|---|
| TB2.2 (hoparlör −) | 32,7 | **8,4** | 31,4 |
| TB1.2 (adaptör −) | 35,9 | **11,7** | 34,6 |
| C1.2 (2200 µ) | 25,2 | **4,6** | 25,4 |
| C7.2 (1000 µ) | 24,2 | **4,3** | 24,4 |
| C6.2 (100 n) | 4,3 | 3,9 | **23,2** (kötü) |
| C24.2 (Zobel) | 15,0 | **2,7** | 15,0 |
| C23.2 (geri besleme toprağı) | 12,8 | **3,1** | 12,8 |
| TB2.2 → C1/C7 (pozitif yarım dalga dönüşü) | 56,2 | **10,0** | 55,0 |

Hoparlör döngüsünün geri besleme dışında kalan GND direnci (V_TB2.2 − V_C23.2): negatif yarım dalgada A 32,1 / B 7,1 / C 30,8 mΩ, pozitif yarım dalgada A 43,9 / B 7,4 / C 42,5 mΩ.

İz dirençleri (2 mm genişlik, üç kartta aynı):
* D1 → U2.5: 61 mm, 15,0 mΩ
* U2.5 → C1.1: 64,5 mm, 15,8 mΩ
* U2.5 → C7.1: 78 mm, 19,1 mΩ
* U2.4 → C25: 6 mm + R33 teli + 50 mm, yaklaşık 14 mΩ
* C25 → J2 → TB2.1: 18,5 + 98 mm, 28,7 mΩ
* U2.5 → C6.1: A/B 22 mm (5,5 mΩ), C 87,5 mm (21,5 mΩ)

### 2.3 Akım döngüleri

Döngü alanı manyetik momentten hesaplandı: m = ½∮r×I dl. İz kısmı iz merkez çizgisinden, GND kısmı FDM ile çözülen gerçek dönüş akımı dağılımından alındı. Öz endüktans ve karşılıklı endüktans Neumann formülüyle, 1 mm hücreye toplanmış akım elemanlarından hesaplandı (kaba bir hesap). GND akımı DC (dirençli) dağılım olarak alındığı için ses frekansında geçerli. MHz'de gerçek dönüş akımı ize daha yakın akacağından, bu değerler HF için üst sınır.

| döngü | A: alan / L / M(TDA giriş) | B | C |
|---|---|---|---|
| L1 hoparlör, negatif yarım: U2.3→U2.4→R33→C25→J2→TB2→hop.→GND→U2.3 | 587 mm² / 109 nH / +1,4 nH | **950 mm² / 122 nH** / −1,3 | 590 / 108 / +1,4 |
| L2 hoparlör, pozitif yarım (C1/C7'den): C→V12→U2.5→U2.4→…→TB2→GND→C | 970 mm² / 233 nH / **+25,4** | 33 mm²\* / 187 nH / +7,6 | 981 / 233 / +25,4 |
| L3 hoparlör, pozitif yarım (adaptörden): TB1→F1→SW→D1→V12→U2.5→…→TB2→TB1.2 | 485 / 156 / +2,2 | 486 / 155 / +2,2 | 485 / 156 / +2,2 |
| L4 dekuplaj 100 nF: U2.5→V12→C6→GND→U2.3 | 88 mm² / **13 nH** / −0,8 (iz 22 mm) | 40 / **14 nH** / −1,1 | **1412 mm² / 110 nH** / −24,0 (iz 88 mm) |
| L5 besleme dalgalanma akımı U2↔C1/C7 | 1503–1591 mm² / 110 nH / −23,9 | 869–949 / 69 nH / −8,7 | 1517–1604 / 111 / −23,8 |
| L7 Zobel: U2.4→R33→R27→C24→GND→U2.3 | 349 mm² / 56 nH / −16,8 | **153 / 31 nH / −2,3** | 349 / 56 / −16,8 |
| L8 geri besleme: U2.4→R25→R26→C23→GND→U2.3 | 1019 mm² | 586 | 1019 |

\* B'deki L2'nin momenti, "8" şeklinde birbirine zıt iki döngünün (aşağı-yukarı çıkış yolu ile üstteki V12 + GND yolu) birbirini götürmesinden küçük çıkıyor. Öz endüktans (187 nH) ve karşılıklı endüktans (7,6 nH) bunu düzeltiyor. Bu nedenle öz endüktans ve M sütunlarına bakılmalı.

TDA giriş döngüsü (U2.1→C22→R24→GND→C23→R26→U2.2) 672 mm² ve güç döngülerinin hemen yanında. JFET giriş döngüsüne en büyük |M| yalnızca 0,05 nH (A) ve 0,025 nH (B), yani ihmal edilebilir; giriş katı güç katından yaklaşık 130 mm uzakta.

**Dekuplaj (100 nF):**
* A/B'de döngü yaklaşık 13–14 nH, artı kondansatörün bacak endüktansı yaklaşık 3–5 nH. 1 MHz'de |Z| ≈ 0,1 Ω. Kabul edilebilir, ama veri sayfasındaki "pine bitişik" düzenin gerisinde.
* C'de U2'ye en yakın HF kondansatörü 64–88 mm uzakta. Döngü yaklaşık 110 nH ve 1 MHz'de |Z| ≈ 0,7 Ω.
* TDA2003'ün bilinen MHz bandı osilasyonu açısından C açıkça en riskli kart.

**Zobel (R27 1 Ω + C24 100 nF):** A/C'de 56 nH (1 MHz'de ωL = 0,35 Ω), B'de 31 nH (0,19 Ω). Zobel 1 MHz'e kadar her iki durumda da R27 baskın kalıyor; yaklaşık 5–10 MHz'de A/C'nin Zobel'i belirgin biçimde zayıflıyor.

---

## 3. Ortak empedans: güç akımlarının hassas topraklara bindirdiği gerilim (mV/A)

Düğüm potansiyelleri U2.3 = 0 referansına göre. Hassas düğümler:
* JFET katı: R32.1 (ada bağlantısı), C5.2
* LM386: U1.2/U1.4, RV1.1, R7.2, C12.2
* ton yığınları: R10.2, R16.2, R17.2, R31.2
* ses potu: RV3.1
* TDA girişi: R24.2, C21.2
* TDA geri beslemesi: C23.2

**Önemli gözlem:** Ön kat düğümleri (JFET, LM386) bütün senaryolarda kendi aralarında **eş potansiyelde** (yayılım 0,000 mV/A). Güç akımı ön kat bölgesinden hiç geçmiyor; bu bölge düzlemin çıkmaz ucu. Yüksek kazançlı noktalara toprak hatası binmiyor. Bu üç kartta da aynı.

Çıkışa yansıyan hata, kabaca şu formülle tahmin edildi: 101·|ΔTDA| + 101·0,175·|ΔSes| + 101·0,175·0,3·|ΔTon|. Burada G_TDA = 1 + 220/2,2 = 101, R24/(R23+R24) = 0,175, ton yığını iletimi 0,3 kabul edildi ve ses potu tam açık (en kötü durum). Eşdeğer döngü kazancı T = hata / 4 Ω.

| senaryo | büyüklük | A | B | C |
|---|---|---|---|---|
| S1: hoparlör negatif yarım (TB2.2→U2.3) | R24.2−C23.2 / U1.4−ton | 0 / 0 | −0,016 / 0,056 | 0 / 0 |
| | çıkışa hata, T | 0 mV/A, %0 | 1,9 mV/A, %0,05 | 0, %0 |
| S2: hoparlör pozitif yarım (TB2.2→C1/C7) | R24.2−C23.2 / U1.4−ton | **0,363 / 10,95** | 0,008 / 2,21 | 0,363 / 11,00 |
| | çıkışa hata, T | 95 mV/A, **%2,4** | 12,6 mV/A, %0,3 | 95, %2,4 |
| S3: hoparlör pozitif yarım (adaptörden, TB2.2→TB1.2) | hepsi | 0 (akım yerel kalıyor) | 0 | 0 |
| S4: besleme dönüşü U2.3→C1/C7 | çıkışa hata, T | 95 mV/A, %2,4 | 14,5, %0,36 | 95, %2,4 |
| S5: besleme dönüşü U2.3→TB1.2 | çıkışa hata, T | 0 | 1,9, %0,05 | 0 |
| Uğultu: adaptör şarj akımı C1/C7→TB1.2 (= S5−S4), ses kısık, G = 55 (100 Hz; C23 470 µ'nun reaktansı yüzünden kazanç düşük) | hoparlörde | 24,0 mV/A | **7,0 mV/A** | 22,6 mV/A |
| | aynı senaryo, 1 kHz (G = 101) | 7,3 | 6,6 | 5,9 |
| | aynı senaryo, ses tam açık (en kötü) | 65,5 | **18,4** | 64,4 |

Uğultu senaryosunda hoparlör gerilimi = G·(V_R24.2 − V_C23.2) + (V_C23.2 − V_TB2.2). İkinci terim yükseltilmiyor, ama A/C'de büyük: +43,9 mV/A, çünkü TB2.2, şarj akımının yolunun öbür ucunda kalıyor. A/C'de bu terim, yükseltilen terimle (−36,6 mV/A) kısmen birbirini götürüyor.

**Pratik büyüklükler:**
* **Distorsiyon:** Tam güçte (4 Ω, yaklaşık 1,25 A tepe) S2 hatası yarım dalga biçimli: A/C'de çıkışın yaklaşık %2,4'ü, B'de %0,3'ü. Bunun 2. harmoniğe dönüşen payı A/C'de yaklaşık %0,5, B'de yaklaşık %0,07. TDA2003'ün kendi THD'si yaklaşık %0,15, ve önündeki LM386 kasıtlı olarak bozuluma sürülüyor. Gitar amfisinde duyulmaz.
* **Kararlılık (dirençli kuplaj):** Döngü kazancı en fazla %2,4, frekanstan bağımsız. Osilasyon riski yok.
* **Kararlılık (manyetik kuplaj):** TDA giriş döngüsüne en büyük M, A/C'de yaklaşık 25 nH (L2, L5), B'de yaklaşık 9 nH. Döngü kazancı T(f) = 2πf·M·101/4 Ω: 10 kHz'de A %4 / B %1,4, 20 kHz'de A %8 / B %2,8. TDA'nın kapalı çevrim bant genişliği dışında düşüyor ve 90° faz kaymasıyla geldiği için en fazla hafif bir tepe yapar, osilasyon değil. HF'de GND akımı ize yaklaşacağı için gerçek değer daha da küçük.
* **Uğultu (yalnızca regülesiz trafolu adaptörde):** Boşta (yaklaşık 60 mA ortalama) 100 Hz şarj darbeleri yaklaşık 0,3 A tepe varsayılırsa, ses kısıkken hoparlörde A/C yaklaşık 7 mV, B yaklaşık 2 mV tepe; ses tam açıkken A/C yaklaşık 20 mV, B yaklaşık 5,5 mV tepe. Sessiz bir odada A/C'nin değeri sınırda duyulabilir. Regüleli SMPS adaptörde şarj darbesi olmadığı için fark kalmıyor.
* **Çıkış gücü:** Hoparlör döngüsündeki toplam bakır direnci negatif yarım dalgada A yaklaşık 76 / B yaklaşık 51 mΩ, pozitif yarım dalgada A yaklaşık 116 / B yaklaşık 70 mΩ. 4 Ω'a göre kayıp −0,17…−0,25 dB (A) ve −0,11…−0,15 dB (B); fark yaklaşık 0,1 dB, duyulmaz. J2 anahtar kontağı ve C25'in ESR'si, bu farktan büyük ya da onunla aynı mertebede.

---

## 4. Teller tek tek: fayda ölçülebilir mi, döngüyü bozan var mı?

B'nin bakırı üzerinde 8 kombinasyon çözüldü (h = 0,5 mm; 0,25 mm ile en fazla %8 fark).

| ölçüt | telsiz (=A) | W1 | W2 | W3 | W1W2 | W1W3 | W2W3 | W1W2W3 (=B) |
|---|---|---|---|---|---|---|---|---|
| R TB2.2→U2.3 (mΩ) | 33,1 | 14,7 | 33,1 | 33,1 | 7,7 | 14,7 | 33,1 | 7,7 |
| R C1.2→U2.3 | 27,1 | 23,1 | 14,3 | 17,6 | 14,3 | 13,5 | 4,7 | 4,7 |
| R C23.2 (geri besleme) / C24.2 (Zobel) → U2.3 | 13,9 / 16,1 | 10,5 / 11,1 | 3,2 / 2,8 | 13,9 / 16,1 | 3,2 / 2,7 | 10,5 / 11,1 | 3,2 / 2,8 | 3,2 / 2,7 |
| S1 kuplajı T (%) | **0** | **0,68** | 0 | 0 | 0,04 | **0,68** | 0 | 0,04 |
| S2 kuplajı T (%) | 2,44 | 1,45 | 1,42 | 1,39 | 1,37 | 0,40 | 0,36 | 0,32 |
| Uğultu, ses kısık, 100 Hz (mV/A) | 25,7 | 4,8 | **32,2** | 25,7 | 6,2 | 4,8 | **32,3** | 6,2 |
| Uğultu, ses tam açık (mV/A) | 71 | 58 | **86** | 29 | 60 | 16 | 44 | 18 |
| L1 hoparlör negatif yarım alanı (mm²) / L (nH) | **587 / 109** | **1142** / 112 | 587 / 109 | 587 / 109 | **951** / 122 | **1142** / 112 | 587 / 109 | **951** / 122 |
| L2'nin TDA girişine M (nH) | 25,3 | 9,3 | 11,2 | 24,4 | 8,3 | 8,4 | 10,2 | 7,4 |
| L5'in TDA girişine M (nH) | −23,8 | −18,7 | −9,6 | −22,8 | −9,5 | −17,8 | −8,7 | −8,6 |
| Zobel L / M (nH) | 57 / −16,8 | 43 / −11,2 | 32 / −2,5 | 57 / −16,8 | 31 / −2,3 | 43 / −11,2 | 32 / −2,5 | 31 / −2,3 |
| Dekuplaj L4 (nH) | 13 | 14 | 13 | 13 | 14 | 14 | 13 | 14 |

* **W1 (G10–G11, 24,8 mm), hoparlör dönüşü kestirmesi:**
  * Fayda: TB2.2 ile TB1.2'yi U2 bölgesine bağlıyor (33 → 15 mΩ). Uğultuyu belirleyen yükseltilmeyen terimi (C23.2 − TB2.2) 45'ten 7 mV/A'ya indiriyor. Uğultuda en etkili tek tel bu.
  * **Zarar:** Hoparlörün negatif yarım dalga dönüş akımını (S1'de 0,62–0,85 A/A) ileri yoldan uzaklaştırıp TDA'nın giriş ve geri besleme toprağı bölgesinden geçiriyor. Telsiz kartta S1'deki ortak empedans tam sıfırken W1 tek başına %0,68'lik bir kuplaj **yaratıyor**. L1 döngüsünü 587'den 1142 mm²'ye **büyütüyor** ve L1'in TDA girişine M'sini +1,4'ten −9,5 nH'ye çıkarıyor.
  * A kartında dönüş akımı tesadüfen ileri yolun hemen yanındaki dar şeritlerden akıyor; bu, manyetik açıdan neredeyse ideal. W1 bunu bozuyor.
* **W2 (G12–G13, 18 mm), U2.3 kanalı ile sol düzlem arası:**
  * Fayda: Zobel ve geri besleme topraklarını U2.3'e bağlıyor (16 → 2,8 mΩ). TDA'nın kendi toprak hatasını 0,354'ten 0,022 mV/A'ya, Zobel'in M'sini −16,8'den −2,5 nH'ye indiriyor. S1'de üzerinden akım geçmiyor (0,001 A).
  * Zarar: Tek başına ya da yalnız W3 ile kullanılırsa uğultu ses kısıkken **kötüleşiyor** (25,7 → 32 mV/A). Çünkü A'da birbirini kısmen götüren iki terimin biri ortadan kalkıyor, ama TB2.2 uzakta kalmaya devam ediyor.
  * W1 ile birlikte kullanılınca W1'in yarattığı S1 kuplajını %0,68'den %0,04'e indiriyor.
* **W3 (G14–G15, 19,6 mm), C1/C7 GND şeridi ile /V12 izinin altındaki düzlem arası:**
  * Fayda: C1/C7 dönüş yolunu kısaltıyor (27 → 17,6 mΩ; diğer tellerle 4,7 mΩ). Ses açıkken etkin olan ton/LM386 terimini yaklaşık 3 kat azaltıyor (S2'de 10,9'dan 3,8 mV/A'ya). Döngüleri bozan bir etkisi yok.
  * Tek başına S2 kuplajını %2,44'ten %1,39'a indiriyor.
* **R32 ve R33:** Üç kartta da zorunlu. R32 giriş adasının tek bağlantısı, R33 çıkışın /V12 izini geçmesi için gerekli; bu kartlar arasında bir fark değil.

**Sonuç:**
* Tellerin elektriksel faydası **ölçülebilir** (dirençler 3–6 kat, kuplajlar 3–8 kat düşüyor), ama mutlak değerler zaten küçük. Telsiz kart (A) kararlılık, gürültü ve güç açısından **yeterli**.
* Teller ancak **üçü birlikte** her ölçütte tutarlı bir iyileşme veriyor (L1 alanı hariç; o da pratikte etkisiz). Alt kümelerin her birinin bir yan etkisi var:
  * W1: S1 kuplajı ve büyük döngü;
  * W2 / W2W3: ses kısıkken daha fazla uğultu;
  * W1W3: S1 kuplajı ve Zobel kuplajı.

---

## 5. Hangi kart, hangi değişiklik?

* **Elektriksel olarak en iyi: B.** Bütün GND dirençlerinde, ortak empedansta, TDA girişine manyetik kuplajda, Zobel ve geri besleme döngülerinde B önde. Tek olumsuz yanı L1 döngüsünün büyümesi; bu da kart üzerindeki hiçbir hassas döngüye ölçülebilir bir etki yapmıyor.
* **En kötü: C.** Tek gerçek riskli fark C'de: U2'nin yanında HF dekuplajı yok (yaklaşık 110 nH). C'yi yapma.
* **Pratik anlam (A ile B arası):**
  * kararlılık ve osilasyon: ikisinde de belirleyici bir fark yok;
  * çıkış gücü: yaklaşık 0,1 dB;
  * distorsiyon: yaklaşık %0,5 ile %0,07 arası 2. harmonik farkı, gitar amfisinde duyulmaz;
  * uğultu: yalnızca regülesiz trafolu adaptörle yaklaşık 7 mV ile 2 mV tepe arası bir fark, sınırda duyulabilir.

**Tek öneri (tel maliyeti dahil): kartA, iki küçük değişiklikle (toplam tel: 2).**

1. **U2.5 ile U2.3 pedleri arasına, bakır tarafa 100 nF X7R.** 1206 SMD uygun: pedlerin merkezleri arası 3,4 mm, kenarları arası 0,8 mm boşluk var, uçlar ped kenarlarına oturuyor. Kısa bacaklı bir seramik kondansatör de olur. Tel gerektirmiyor. Dekuplaj döngüsü yaklaşık 13 nH'den yaklaşık 3–5 nH'ye iniyor ve TDA2003 veri sayfasındaki "pine bitişik 100 nF" koşulu sağlanıyor. C6 yerinde kalsın.
2. **Dolgunun kenar boşluğu:** B'nin `.kicad_dru` dosyasındaki düzeltilmiş J1/J2 kuralını ve "GND kaplama kenar 0,5 mm" kuralını A'ya aktarıp zone'u yeniden doldur. A/C'de bakır kart kenarına 0,2 mm'ye kadar geliyor: elle kesimde bakır kalkabilir ve metal kutuya temas ederse rastgele bir şase-GND bağlantısı oluşur. Elektriksel bedeli yok: B-telsiz sonuçları A ile aynı.

**Koşullu alternatif:** Regülesiz trafolu adaptör kullanılacaksa ya da en düşük uğultu ve kuplaj isteniyorsa, **kartB'yi üç teliyle birlikte** yap (toplam tel: 5) ve yine 1. maddedeki kondansatörü ekle. Tellerin alt kümelerini kullanma (bölüm 4).

İsteğe bağlı: Şematik notu C7'nin (1000 µ) de U2.5'in yanında olmasını istiyor. Mevcut yerleşimde C7 78 mm iz uzakta (L5 ≈ 110 nH). Yer bulunursa U2.5–U2.3 arasına bakır tarafta 220–470 µ düşük ESR'li bir elektrolitik eklemek, L5 döngüsünü ve onun TDA girişine kuplajını (−24 nH) en çok azaltacak değişiklik olur. Tel gerektirmez, ama mekanik olarak denenip görülmeli.

---

## 6. Yöntem ve varsayımlar

* **Kaynak verisi:** `pcbnew` Python API (KiCad 10.0.8): footprint, ped, iz, zone dolgusu. Bağlantı denetimi `kicad-cli pcb drc --schematic-parity`, kopyalar üzerinde.
* **GND direnci:** GND bakırı (zone dolgusu ∪ GND pedleri) 0,25 mm (doğrulama için 0,5 mm) ızgarada rasterlendi; 4-komşu direnç ağı kuruldu. Çözüm, **saf Python** kümelemeli multigrid ön koşullandırıcılı esnek CG ile yapıldı (yakınsama 30–70 iterasyon, kalan < 1e-8).
  * 35 µm Cu, 20 °C. Kalay kaplama dirençleri biraz düşürür; 18 µm bakırda ise iki katına çıkarlar. Bütün karşılaştırmalar orantılı olduğu için sıralama değişmez.
  * Pedlerde akım, ped hücrelerine eşit dağıtıldı ve potansiyel ortalama alındı.
  * Teller ve R32: 0,5 mm² Cu (≈ Ø0,8) + 2 × 0,05 mΩ lehim.
* **Senaryolar:** Her terminal için "+1 A terminal, −1 A U2.3" çözüldü; diğer senaryolar süperpozisyonla elde edildi. C1/C7 arasındaki paylaşım 2200:1000 kabul edildi.
* **Döngüler:** Döngü alanı manyetik momentten (iz filamanı + GND'nin DC akım dağılımı), öz ve karşılıklı endüktans Neumann formülüyle (1 mm hücre; şerit öz terimi yaklaşık) hesaplandı. Değerler kaba (±%20), ama kartlar arası oranlar sağlam.
* **Kazanç varsayımları:** TDA G = 101 (100 Hz'de C23 nedeniyle yaklaşık 55), giriş bölücüsü 0,175, ton yığını 0,3, R_L = 4 Ω. 8 Ω hoparlörde bütün akım kaynaklı hatalar yarıya iner.
* **Doğrulamalar:**
  * h = 0,5 ile 0,25 mm arasındaki fark en fazla %8.
  * B-telsiz ≡ A (en fazla %0,4).
  * L1 öz endüktansı (109 nH) elle yapılan dikdörtgen döngü tahminiyle (yaklaşık 125 nH) uyumlu.
  * Kayıtlı ve yeniden doldurulmuş zone dolguları aynı.
* **Belirsizlikler:**
  * HF davranışı DC dağılımıyla üst sınır olarak verildi.
  * Kart dışı kablolama (hoparlör, adaptör, anahtar kabloları, kutu ve şase topraklaması) hesaba katılmadı. Bunlar kart içi farklardan büyük olabilir: örneğin giriş jakının gövdesi ile hoparlör veya adaptör eksisinin kutuda ayrı noktalardan şaseye bağlanması.

## 7. Görseller

* `gorsel/kartA.png`, `kartB.png`, `kartC.png`: B.Cu, F.Cu ve tel çizimleri.
* `gorsel/gucA.png`, `gucB.png`, `gucC.png`: güç katının yakın görünümü.
* `gorsel/J_A_TB2_h025.png` ve `J_B_TB2_h025.png`: S1 (TB2.2→U2.3) GND akım yoğunluğu (log ölçek, 3 dekad). A'da akım TB2/V12 ve çıkış izlerinin yanındaki dar şeritlerden aşağı inip yukarı çıkıyor. B'de W1/W2 üzerinden U2'nin solundan dolaşıyor.
* `gorsel/J_A_C6_h025.png`, `J_B_C6_h025.png`, `J_C_C6_h025.png`: dekuplaj dönüş akımı.
* `gorsel/raster_B_h0.5.png`: raster kontrolü.

## 8. Betikler ve yeniden üretim (bu klasörde, `python3 -I` ile)

```
betikler/01_cikar.py   kartX/amfi_yeni.kicad_pcb veri/kartX.json      # footprint/ped/iz/zone dökümü
betikler/02_fark.py    veri/kartA.json veri/kartB.json                # fp/iz/zone farkları
betikler/03_netizleri.py veri/kartA.json /V12 ...                     # net izleri, uzunluklar
betikler/04_gnd_poligon.py kartX/amfi_yeni.kicad_pcb veri/gndX.json   # GND bakırı, adalar, ped bağlantıları
betikler/05_gnd_cozucu.py X 0.25 [1|0|W1W3..]                         # 2B direnç çözümü (saf Python MG-CG)
betikler/06_analiz.py  X 0.25 [secim]                                 # senaryolar, döngü alanları, iz dirençleri, |J| haritası
betikler/07_karsilikli_enduktans.py X 0.25 [secim]                    # öz ve karşılıklı endüktans
betikler/08_ozet.py    0.25 A=A B=B C=C B-telsiz=B_telsiz             # Markdown tablolar -> veri/ozet_*.md
```

Ara çıktılar: `veri/` (JSON ve özet tabloları: `veri/ozet_h0.25_A_B_C_B-telsiz.md`, `veri/ozet_h0.5_telsiz_W1_…md`), `calisma/` (DRC raporları, kart kopyaları, potansiyel alanları, günlükler).
