# Gitar Amfisi Kartları A / B / C — Bağımsız İnceleme Raporu

Tarih: 2026-12-04 · İnceleyen: bağımsız PCB/elektronik incelemesi (Claude)
Kapsam: `kartA`, `kartB`, `kartC` (12 V, BF245B JFET giriş → LM386 ön kat → ISF ton katı → TDA2003 güç katı; tek yüzlü B.Cu, ev tipi lazer/boya yakma + asit, elle lehim)

---

## 0. Kısa karar

| Sıra | Kart | Puan /100 |
|---|---|---|
| 1 | **B** | **81** |
| 2 | A | 76 |
| 3 | C | 75 |

**Üretim önerisi: Kart B.** Ancak şu koşullarla: üç GND telinin (W1, W2, W3) **üçü birden** ve **yalıtımlı** telle takılmalı (ayrıntı: §6).

Bir cümleyle gerekçe: A ve C'de TDA2003'ün GND pini (U2.3) izlerle çevrilmiş durumda. Bu yüzden hoparlör dönüşü, ana besleme kondansatörleri ve Zobel kondansatörü U2.3'e ancak 100–180 mm'lik dolambaçlı bakır yollardan ulaşıyor ve TDA2003'ün besleme dönüş akımı sinyal toprağının üzerinden geçiyor. B, üç üst yüz teliyle bu yolları kısaltıyor ve çıkışa yansıyan toprak hatasını 3–6 kat azaltıyor. B'nin bedeli 3 fazladan tel, 6 lehim noktası ve yaklaşık 15 dakikalık iş. C ile A arasındaki tek fark ise kâğıt üstünde kalıyor.

---

## 1. Yöntem

Kart dosyalarına dokunulmadı. Tüm çalışma `_analiz/` altındaki kopyalarda yapıldı.

1. **Dosya karşılaştırması:** md5 ve metin diff; pcbnew Python API ile footprint, iz, zone ve ped düzeyinde fark çıkarıldı.
2. **DRC:** `kicad-cli pcb drc --refill-zones --schematic-parity` üç kartta çalıştırıldı. Ayrıca B, A'nın kural dosyasıyla da denetlendi.
3. **GND direnç alanı çözümü (ölçüm yerine hesap):**
   - Her kartta GND bakırı (dolu zone, GND izleri ve GND pedleri) pcbnew'den çıkarılıp 0,2 mm ızgarada rasterleştirildi.
   - Laplace denklemi, kendi yazdığım C çözücüyle (`_analiz/gsolve.c`, ön koşullu eşlenik gradyan) çözüldü.
   - Varsayımlar: 35 µm Cu, ρ = 1,72·10⁻⁸ Ω·m, yani levha direnci 0,491 mΩ/□. Pedler lehimle dolu ve eşpotansiyel kabul edildi.
   - Teller topaklı direnç olarak modellendi. R32 (0R GND köprüsü) 1 mΩ alındı. B'nin 0,5 mm² telleri, boy + 2 mm payla, 0,8–1,0 mΩ alındı.
   - Senaryolar (her biri 1 A):
     - **S1:** TB2.2 → U2.3 (hoparlör akımı, TDA2003 akım çekerken)
     - **S2:** TB2.2 → C1/C7 (hoparlör akımı, TDA2003 akım verirken; dönüş besleme kondansatörlerine)
     - **S3:** U2.3 → C1/C7 (TDA2003 besleme dönüşü)
     - **S4:** TB1.2 → C1/C7 (adaptör/şarj ve dalgalanma akımı)
4. **Çıkışa yansıyan hata (ngspice):**
   - Ton katı, VOL ve TDA2003 giriş ağı KiCad netlistinden otomatik olarak SPICE'a çevrildi.
   - Her GND pedine, alan çözümünden bulunan gerilim AC kaynak olarak bağlandı.
   - TDA2003 şu şekilde modellendi: V_out = 101·V(U2.1) − 100·V(C23.2). Kazanç 1 + R25/R26 = 1 + 220/2,2 olarak alındı.
   - Hata, hoparlör dönüş ucuna (TB2.2) göre hesaplandı: **e (mV/A)**.
5. **Geodezik yol uzunluğu:** Bakır üzerinden U2.3'ten kritik GND pedlerine en kısa yol (Dijkstra). Bu, YF döngü endüktansı için bir göstergedir.
6. **Montaj/üretim metrikleri:** Tel sayısı ve boyu, lehim noktası, tel güzergâhının başka net pedlerine mesafesi, delik sayısı, bakırın kenara mesafesi.

Sınırlamalar:
- Tezgâhta ölçüm yapılmadı.
- TDA2003'ün iç YF davranışı modellenmedi; kararlılık yorumları endüktans tahminine dayanıyor.
- Alan çözümü DC/AF içindir (deri etkisi ve endüktans dahil değil).

---

## 2. Kartlar arasındaki farkların tam listesi

Şema (`.kicad_sch`) ve netlist üç kartta da **bayt bayt aynı**. Kart boyutu (178,1 × 98,3 mm), 241 iz ve tüm bileşen yerleşimi aynı.

### A ↔ C (neredeyse aynı kart)

| # | Fark | Gerçek etki |
|---|---|---|
| C-1 | **C6.2** (12 V hattının 100 nF YF dekuplajı, GND pedi) kaplamaya termal ayak yerine **tam (solid)** bağlanmış (`zone_connect 2`) | U2.3'e DC direnç 3,81 → 3,61 mΩ (−0,2 mΩ). Termal ayakların ek endüktansı ≈ 0,2 nH. C6 döngüsünün toplam endüktansı ise onlarca nH (yaklaşık 19 mm bakır yol). **Ölçülebilir veya duyulur bir etkisi yok.** Elle lehimde bu ped biraz daha fazla ısı çeker (küçük olumsuzluk). |
| C-2 | `.kicad_pro` içinde `"netlist": "./"` | Sadece proje ayarı; karta etkisi yok. |
| C-3 | Zone dolgusunda C6 çevresinde +0,17 cm² | C-1'in doğal sonucu. |

### A ↔ B

| # | Fark | Gerçek etki |
|---|---|---|
| B-1 | **3 adet üst yüz GND teli:** W1 = G10–G11 (24,8 mm), W2 = G12–G13 (18,0 mm), W3 = G14–G15 (19,6 mm). Toplam 62,4 mm, 0,5 mm² tel, **6 ek lehim noktası / delik (Ø1,15)**. Güzergâh Eco1.User katmanında belgelenmiş. | **Belirleyici fark.** GND dönüş dirençleri 4–6 kat, çıkış hatası 3–6 kat düşüyor; Zobel GND yolu 102 → 36 mm (§3, §4). |
| B-2 | Kural dosyası (`.kicad_dru`) düzeltilmiş. A/C'deki "On panel jak çevresi kenar" kuralının koşulu `A.intersectsCourtyard('J1')` GND zone'unu da yakalıyor. Bu yüzden **A/C'de tüm GND kaplaması karta 0,2 mm'ye kadar yaklaşıyor**; ölçülen dolgu kenar mesafesi 0,20 mm, amaçlanan 1,0 mm idi. B'de zone ve Edge.Cuts hariç tutulmuş ve zone için 0,5 mm kuralı eklenmiş (ölçülen 0,50 mm). | A/C'de kartı elle keserken (testere/makas, ±0,3–0,5 mm) kaplama kenarı yırtılabilir veya çapak yapabilir. Metal kutuya değerse GND rastgele noktadan şaseye bağlanabilir. Küçük ama gerçek bir üretim kusuru. B'de yok. |
| B-3 | Q1 yanına "düz yüz →" serigrafisi | JFET'i ters takma hatasını önler. Montaja küçük ama somut katkı. |
| B-4 | R33 değeri "0R" yerine "Tel köprü Ø0,8" | Sadece etiket. Montajcı için daha açık. |
| B-5 | Q1-D izinde gereksiz üst üste binen segment temizlenmiş | Elektriksel olarak aynı (DRC ve bağlantı aynı). |
| B-6 | GND dolgu alanı 97,28 → 95,73 cm²: G pedlerinin boşlukları, 0,5 mm kenar payı, sol kenarda 1,5 mm'den ince kalan şeridin düşmesi | Etkisiz. Lazerle kazınacak alan ≈ +1,5 cm² (yaklaşık %3), yani süre farkı yok denecek kadar az. |

**DRC:** Üç kart da 0 ihlal, 0 bağlantısız, şema eşleşmesi tam. B, A'nın kurallarıyla da temiz çıkıyor.

---

## 3. GND direnç alanı sonuçları (mΩ = mV/A, U2.3 referanslı)

### 3.1 Temel dönüş dirençleri

| Yol | A | B | C |
|---|---|---|---|
| TB2.2 (hoparlör −) → U2.3 | **30,7** | **7,35** | 30,2 |
| C1/C7 (2200 µF + 1000 µF) → U2.3 | **23,4** | **3,9** | 23,4 |
| C6.2 (100 nF YF dekuplaj) → U2.3 | 3,81 | 0,96 | 3,61 |
| TB1.2 (adaptör −) → C1/C7 | 55,6 | 11,3 | 55,1 |

Bakır gerilim haritası (`_analiz/A/v1.pgm`) şunu gösteriyor: A/C'de hoparlör dönüş akımı TB2.2'den kartın sağ kenarı boyunca aşağı iniyor, sağ alt köşeden dönüp ortadaki dar şeritten U2.3'e geri çıkıyor. Bu yaklaşık 160 mm'lik bir dolambaç.

### 3.2 Sinyal toprağının kirlenmesi (S2: hoparlör akımı verirken)

| Düğüm (U2.3'e göre, mV/A) | A | B | C |
|---|---|---|---|
| R24.2 / C21.2 (TDA2003 giriş referansı) | −10,9 / −11,1 | −0,23 / −0,24 | −10,9 / −11,1 |
| C23.2 (TDA2003 geri besleme toprağı) | −11,2 | −0,24 | −11,2 |
| U1.4 / J1.S / R6.2 (LM386, giriş jakı, JFET) | −21,7 | −2,5 | −21,7 |

Yorum:
- A/C'de TDA2003'ün akım verme yarı dalgasındaki dönüş akımı, kartın sinyal toprağı bölgesinin içinden geçiyor. Bu klasik bir ortak empedans hatası.
- Olumlu tarafı: ön kat bölgesinin (J1, JFET, LM386) **kendi içinde** gerilim farkı her üç kartta da 0,000 mV/A. Ön kat toprağı yıldız gibi tek noktadan asılı ve tam kazanç zincirinden geçen bir toprak hatası yok. Kirlenme, LM386 çıkışından sonraki ton katı ve güç katı arayüzünde ortaya çıkıyor.

### 3.3 Hangi tel ne işe yarıyor? (B'de alt kümeler)

| Takılı teller | e₁ çekme (mV/A) | e₂ verme (mV/A) |
|---|---|---|
| hiçbiri (≈A) | 32,7 | 44,2 |
| yalnız W1 | **65,5 (daha kötü!)** | 8,5 |
| yalnız W2 | 32,7 | 32,2 |
| yalnız W3 | 32,7 | 47,7 |
| W1+W2 | 14,5 | 13,4 |
| W2+W3 | 32,7 | 26,7 |
| W1+W3 | 65,5 | 2,6 |
| **W1+W2+W3 (B)** | **14,5** | **7,7** |

Tek başına W1, hoparlör akımının çekme yarı dalgasını sinyal toprağından geçirdiği için durumu kötüleştiriyor. **Teller bir set olarak çalışıyor; eksik takılırsa B, A'dan kötü olabilir.**

---

## 4. Çıkışa yansıyan etki: kâğıt üstünde mi, duyulur mu?

SPICE ile bulunan çıkış hata gerilimi (hoparlör uçlarında, 1 kHz; 100 Hz ve 5 kHz değerleri benzer):

| Senaryo | VOL | A | B | C |
|---|---|---|---|---|
| S1 çekme yarı dalgası | maks | 33,1 | 14,5 | 32,6 |
| S2 verme yarı dalgası | maks | 45,2 | 7,7 | 45,7 |
| S2 verme yarı dalgası | yarım | 52,1 | 5,6 | 52,6 |
| S4 adaptör dalgalanması (100 Hz) | maks | 42,4 | 8,0 | 42,9 |

Bunu gerçek koşullara çeviriyorum (4 Ω hoparlör, ≈5 W, I_tepe ≈ 1,6 A):

| Etki | A / C | B | Duyulur mu? |
|---|---|---|---|
| Kazanç / sönüm faktörü sapması (e/R_L) | ≈ %1,1 (−0,1 dB) | ≈ %0,2–0,4 | **Hayır.** Kâğıt üstünde kalır. |
| Toprak geri beslemesiyle kararsızlık (AF) | Döngü kazancı ≈ 0,01 | ≈ 0,003 | **Hayır.** İkisi de 1'in çok altında. |
| Yarım dalga asimetrisinden H2 (≈0,21·Δe/R_L) | ≈ %0,06 | ≈ %0,04 | **Hayır.** TDA2003'ün kendi THD'si ≈%0,15 ve amfide bilinçli distorsiyon var. |
| 100 Hz uğultu, **SMPS adaptörle** | ihmal edilebilir | ihmal edilebilir | **Hayır.** Dalgalanma 50 kHz üstünde; ses bandında akım yok. |
| 100 Hz uğultu, **trafolu (doğrultuculu) adaptörle**, örneğin 0,2 A rms dalgalanma akımı | ≈ 8–10 mV rms → 90 dB/W/m hoparlörde ≈ 43 dB SPL | ≈ 1,6 mV rms → ≈ 28 dB SPL | **A/C'de sessiz odada, VOL konumundan bağımsız, hafifçe duyulabilir; B'de duyulmaz.** |
| Zobel (R27 1 Ω + C24 100 nF) GND yolu | bakırda **102 mm**, ≈ 100 nH | **36 mm**, ≈ 30 nH | Zobel köşe frekansı 1,6 MHz. A'da 100 nH bu frekansta ≈1 Ω reaktans, yani Zobel'in kendi direnci kadar. Zobel MHz bölgesinde büyük ölçüde etkisizleşiyor. TDA2003 YF salınımına yatkın bir entegre; bu risk A/C'de belirgin biçimde daha yüksek. Salınım olursa ısınma, "kumlu" ses ve skopla görülen MHz taşıyıcısı olarak **ölçülür veya duyulur**. Kesin değil, risk. |
| Ana besleme kondansatörleri C1/C7'ye GND yolu | 183 mm | 79 mm | YF dekuplajı C6 (19 mm, her kartta aynı) yaptığı için etkisi düşük; tepe akımlarda besleme sarkması biraz daha az. |

**Sonuç:** Normal kullanımda (SMPS adaptör, amfi salınmıyor) A/C ile B arasındaki fark **ölçülebilir ama duyulmaz** düzeyde. Fark iki senaryoda gerçek sonuca dönüşebilir:
1. Trafolu adaptörle 100 Hz uğultu (A/C'de yaklaşık 15 dB daha yüksek).
2. Zobel'in uzak topraklanması yüzünden TDA2003'ün YF kararlılık payının azalması.

B, her iki riski de düşük maliyetle kapatıyor. C'nin A'ya göre farkı (C6 solid) her ölçütte gürültü seviyesinde.

---

## 5. Montaj ve ev üretimi

| Ölçüt | A | B | C |
|---|---|---|---|
| Üst yüz tel köprüleri | 2 (R32 GND, R33 çıkış; her biri 10,16 mm) | **5** (+W1 24,8, W2 18,0, W3 19,6 mm) | 2 |
| Toplam köprü teli | ≈ 20 mm | ≈ 83 mm | ≈ 20 mm |
| Köprü lehim noktası | 4 | **10** | 4 |
| Toplam delik | 181 | 187 (+6 × Ø1,15) | 181 |
| Tel güzergâhının başka net bacaklarına en yakın mesafesi | — | W2 → C24.1 (Zobel düğümü) **0,4 mm**; W3 → C17.2 0,6 mm; W1 → C6.1 (**+12 V**) 0,8 mm | — |
| Kaplamaya solid bağlı GND pedi (elle lehimde ısı çeker) | 3 | 9 (6 G pedi solid) | 4 |
| Kaplamanın karta mesafesi | **0,20 mm** (kural hatası) | 0,50 mm | **0,20 mm** |
| İz genişliği / boşluk | ≥1,6 mm / ≥0,8 mm (aynı) | aynı | aynı |
| Kazınacak (boya yakılacak) alan | referans | ≈ +1,5 cm² | ≈ −0,2 cm² |
| Montaj yardımı | — | Q1 "düz yüz" yön işareti; R33 "tel köprü" etiketli | — |

Montaj riski değerlendirmesi:
- B'nin telleri çıplak takılırsa W2'nin C24.1'e değmesi R27'yi (1 Ω) doğrudan TDA2003 çıkışı ile GND arasına bağlar. W1'in C6.1'e değmesi ise +12 V'u GND'ye kısa devre eder ve sigortayı attırır.
- Footprint zaten yalıtımlı 0,5 mm² tel (dış çap 2,1 mm) öngörüyor; yalıtımlı tel kullanılırsa risk düşük.
- Tel iş yükü yaklaşık 10–15 dakika.
- Lazer üretimi açısından üç kart pratikte aynı. Tek gerçek fark A/C'nin 0,2 mm kenar bakırı.

---

## 6. Kriterler, ağırlıklar ve puanlar

| Kriter | Ağırlık | A | B | C | Gerekçe |
|---|---|---|---|---|---|
| **Elektriksel:** toprak dönüşleri, akım döngüleri, dekuplaj, kararlılık, uğultu | 45 | 30 | **40** | 30 | A/C'de U2.3 izole, 23–31 mΩ ortak empedans, sinyal toprağında güç akımı, Zobel GND yolu 102 mm. B bunları 3–6 kat iyileştiriyor ama ideal yıldız toprak değil (ön kat bölgesi hâlâ 2,5 mV/A kayıyor). C6 solid: +0,2 mΩ etkisiz. |
| **Montaj rahatlığı:** tel sayısı ve boyu, lehim noktası, hata riski | 30 | **27** | 19 | 26 | B: +3 tel, +62 mm, +6 lehim noktası. Teller canlı bacaklara 0,4–0,8 mm geçiyor, yalıtım şart. Eksik takılırsa daha kötü. Solid pedler. Artısı Q1 yön işareti. C: C6.2 solid, lehimi biraz zorlaştırır. |
| **Lazerle evde üretim** | 15 | 13 | 13 | 13 | İz ve boşluklar aynı ve rahat. A/C'de kaplama kenara 0,2 mm (−). B'de +6 delik (−), ama kenar 0,5 mm (+). Net fark yok. |
| **Tasarım dosyası doğruluğu:** DRC kuralları, dokümantasyon | 10 | 6 | **9** | 6 | A/C'nin DRU'sunda zone'u yakalayan kenar kuralı hatası var. B düzeltmiş, tel güzergâhı Eco1'de belgelenmiş. |
| **Toplam** | **100** | **76** | **81** | **75** | |

---

## 7. Üretim önerisi

**Kart B üretilsin.** Montajda dikkat edilecekler:
1. W1 (G10–G11), W2 (G12–G13) ve W3 (G14–G15) **üçü birlikte** takılmalı. Tek başına W1 sonucu kötüleştiriyor (§3.3).
2. **Yalıtımlı** 0,5 mm² tel kullanılmalı. Tel, C24.1, C6.1 (+12 V) ve C17.2 bacaklarından uzak geçirilmeli.
3. G pedleri kaplamaya solid bağlı; en az 40–60 W havya ve kısa, sıcak lehim önerilir.
4. İlk çalıştırmada akım sınırlı besleme ve 4 Ω yük ile TDA2003 çıkışına skop bakılmalı (MHz salınım kontrolü).

A ile C arasında seçim yapılacak olsaydı fark önemsiz olurdu. A biraz daha kolay lehimlenir; C'nin C6 solid bağlantısı ölçülebilir bir fayda sağlamıyor.

Not, puanlamaya dahil değil: Bir sonraki revizyonda U2.3'ü çevreleyen izler yeniden yönlendirilip TDA2003 GND'si, C1/C7, TB1/TB2 ve C24 doğrudan kaplamayla birleştirilirse B'nin elektriksel faydası **telsiz** elde edilebilir. Böyle bir kart her üçünü de geçer.

---

## 8. Ek: dosyalar

`_analiz/` klasöründe:
- `stats.py`, `fps.py`: fark çıkarma
- `refill.py`: zone yeniden doldurma
- `extract.py`: GND bakırını rasterleştirme
- `gsolve.c`: alan çözücü
- `tab.py`: tablolar
- `mkspice.py`, `runspice.py`: SPICE
- `geo.py`: geodezik yol uzunlukları
- `{A,B,C}/r*.txt`: ped gerilimleri
- `{A,B,C}/v*.pgm`: gerilim haritaları
- `{A,B,C}/drc.json`: DRC çıktıları
- `V/`: tel alt kümesi çözümleri

Orijinal `kartA/B/C` dosyaları değiştirilmedi.
