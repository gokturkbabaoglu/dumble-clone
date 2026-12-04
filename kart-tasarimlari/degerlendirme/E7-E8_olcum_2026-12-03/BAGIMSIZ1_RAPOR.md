# Bağımsız PCB İncelemesi: kartA / kartB / kartC (12 V gitar amfisi)

**Sonuç: kartA üretilmeli.** Puanlar: **kartA 86**, kartB 81, kartC 79 (100 üzerinden).

kartB'deki fazladan GND telleri hesapta gerçek bir iyileşme sağlıyor (miliohm düzeyinde), ama çalışan amfide duyulacak bir fark yaratmıyor. Buna karşılık 3 tel, 6 lehim noktası ve bir kısa devre riski ekliyor. kartC'de güç katının (TDA2003) yerel 100 nF dekuplaj kondansatörü (C6) kaldırılıp uzaktaki C2'nin yanına taşınmış. Bu, güç katının kararlılığını kötüleştiren tek gerçek elektriksel geri adım.

---

## 1. Yöntem

- Kart dosyalarına dokunulmadı. Tüm işlemler `_kopya/` (DRC, render) ve `_analiz/` (betikler, sonuçlar) içinde yapıldı.
- `diff` ile dosya karşılaştırması yapıldı: üç kartta da `.kicad_sch`, `netlist.net`, `.kicad_pro` ve kütüphaneler **bit düzeyinde aynı**. Yalnız `.kicad_pcb` dosyaları farklı, kartB'de ek olarak `.kicad_dru` da farklı.
- pcbnew API ile yapısal karşılaştırma yapıldı (ayak izi konumları, izler, bölgeler; `_analiz/dump.py` ve `cmp.py`).
- kicad-cli DRC çalıştırıldı (şema eşleşmesi kontrolü ve bölge yeniden doldurmayla birlikte). Ayrıca kartB, kartA'nın kurallarıyla da denendi.
- **Toprak direnci hesabı:** B.Cu GND kaplaması, GND pedleri ve izleri ızgaraya döküldü. Izgara aralığı 0,4 mm; 0,2 mm ile çapraz kontrolde fark %3'ün altında kaldı. Sonra eşlenik gradyan yöntemiyle levha direnci çözüldü (`_analiz/raster.py`, `solve.c`, `ground.py`). Varsayımlar: 35 µm bakır (0,49 mΩ/kare), atlama telleri Ø0,8 mm bakır (34 µΩ/mm) ve her tele 4 mm büküm payı. Sonuçlar mΩ cinsinden, yani 1 A akım başına mV olarak verildi (`_analiz/ground_out.txt`).
- İz yolu uzunlukları, ağ grafiği üzerinde Dijkstra algoritmasıyla bulundu (`_analiz/path.py`).
- Tellerin parça gövdeleri ve yakın pedlerle ilişkisi kontrol edildi (`_analiz/wires.py`).

## 2. Kartlar arasındaki farkların tam listesi

| # | Fark | kartA | kartB | kartC |
|---|------|-------|-------|-------|
| 1 | Üst yüz GND telleri W1 (G10–G11, 24,8 mm), W2 (G12–G13, 18,0 mm), W3 (G14–G15, 19,6 mm) | yok | **var** | yok |
| 2 | C6 (100 nF, V12 dekuplajı) konumu | (192,6; 52,8), U2'ye yakın | A ile aynı | **(120,5; 38,8)**, C2'nin yanında |
| 3 | `.kicad_dru`: GND kaplamasının kenar boşluğu | 0,2 mm (J1/J2 kuralı bölgeyi de yakalıyor) | 0,5 mm (açık bir kural) | 0,2 mm |
| 4 | Q1-D izinde küçük bir kırılma (2 segment yerine 1 segment) | 2 segment | 1 segment | 2 segment |
| 5 | R33'ün değer metni | "0R" | "Tel köprü Ø0,8" | "0R" |

Bunların dışında kalan her şey (bütün izler, diğer 85 ayak izi, 0,8 mm boşluk, 1,5–2 mm iz genişlikleri, ped çapları, tel köprüler R32/R33) üç kartta aynı. **Üç kart da DRC'den 0 hata ve 0 bağlantısız öğeyle geçiyor; şemayla da tam uyumlu.** kartB, kartA'nın kurallarıyla da temiz geçiyor. Yani B'deki kural gevşetmeleri gerekli değildi.

## 3. Her farkın gerçek etkisi

### 3.1 Ortak temel: toprak topolojisi (üç kartta aynı ve iyi)

- J1 giriş jakı, Q1 (BF245), TR1, RV4, LM386 ve RV1 toprakları, güç akımı yolu dışında kalan **çıkmaz bir kolda**. Hoparlör akımı (TB2.2'den C1.2'ye veya U2.3'e) ve besleme akımı (TB1.2'den C1.2'ye) için yapılan bütün senaryolarda bu noktaların hepsi **aynı potansiyelde** (örneğin kartA'da hepsi 2,372 mΩ). Dolayısıyla güç akımı girişe ya da LM386'nın girişine hiç fark gerilimi bindirmiyor. Toplam kazanç ~75–80 dB olmasına rağmen toprak üzerinden kendi kendine salınma riski üç kartta da pratikte yok.
- **R32 (GND–GND tel köprüsü) zorunlu.** Hesapta R32 çıkarıldığında giriş bölgesi toprağı kopuyor (`kartA_telsiz_R32` sütununda "nan"). Bu üç kart için de aynı; montajda unutulmamalı.
- Ön katın kendi besleme akımının yarattığı yerel düşüm (J1.S ile U1.4 arası ~1,4 mΩ × ~10 mA ≈ 14 µV) üç kartta aynı.

### 3.2 Fark 1: kartB'nin üç GND teli

Hesaplanan toprak dirençleri (mΩ, yani 1 A başına mV):

| Yol | kartA | kartC | kartB | kartB, tellersiz |
|-----|------:|------:|------:|------:|
| TB2.2 (hoparlör dönüşü) → C1.2 (ana elektrolitik) | 58,6 | 57,8 | **10,7** | 58,6 |
| TB2.2 → U2.3 (TDA2003 GND) | 34,0 | 32,9 | **8,6** | 34,0 |
| TB1.2 (DC giriş GND) → C1.2 | 61,8 | 61,0 | **14,0** | 62,0 |
| U2.3 → C1.2 | 25,9 | 26,2 | **5,4** | 25,9 |
| Ön kat toprağı (U1.4) ile TDA giriş toprağı (R24.2/RV3.1) arasındaki fark, hoparlör akımı başına | 11,5 | 11,6 | **2,4** | 11,5 |
| TDA girişi (R24.2) ile geri besleme toprağı (C23.2) arasındaki fark | 0,38 | 0,38 | 0,01 | 0,38 |

"kartB, tellersiz" sütunu kartA ile birebir aynı çıkıyor. Bu, tellerin B'deki tek elektriksel değişiklik olduğunu doğruluyor. İyileşme kâğıt üstünde büyük (yaklaşık 4–5 kat), ama amfideki karşılığı şöyle:

- **Geri besleme ve distorsiyon:** Hoparlör akımı, ön kat ile güç katı toprakları arasında 11,5 mΩ × I fark oluşturuyor. Bu fark sinyale LM386 çıkışından sonra giriyor, dolayısıyla yalnızca son bölümün kazancıyla büyüyor. Bu kazanç yaklaşık 3,5: ton katı kaybı ~0,2 × R23/R24 bölücüsü 0,175 × TDA kazancı 101 (1+220/2,2). 4 Ω yükte döngü kazancı ≈ 0,0115 × 3,5 / 4 ≈ **%1 (−40 dB)**. kartB'de ≈ **%0,2 (−53 dB)**. İkisi de kararlılık sınırının çok altında. Akım yarım dalga olduğu için bu bir miktar çift harmonik ekler. Ancak tam seste, sürüşlü bir gitar amfisinde %1'in altındaki ek distorsiyon duyulmaz.
- **Uğultu:** Regüleli bir SMPS adaptörle besleme akımında 100 Hz bileşeni yok, yani fark da yok. Regülesiz trafolu bir adaptörde 0,5 A'lik şarj darbelerinin hoparlöre etkisi kabaca A'da ~20 mV, B'de ~4 mV olur. Bu sessiz odada sınırda duyulabilecek bir seviye. Ancak aynı adaptörde baskın uğultu yolu V12 dalgalanmasının kendisi (R1/C3, R2/C5 filtreleri) ve bu yol üç kartta aynı. Asıl önerim regüleli adaptör kullanmak.
- **Güç ve sönümleme:** TB2.2 ile U2.3 arası 34 mΩ, 4 Ω yükle seri bağlı demek. Bu yaklaşık %0,85, yani ~0,07 dB çıkış kaybı; B'de ~0,02 dB. Kırpılma tavanındaki fark ~30 mV, yani ~0,05 dB. **Duyulmaz.**
- **Bedeli:** 3 ek tel (toplam ~62 mm, büküm payıyla ~75 mm) ve 6 ek lehim noktası. Tel köprü sayısı 2'den 5'e çıkıyor. Ayrıca **W1 teli, R33'ün (TDA2003 çıkışı, ~6 V DC) 2 numaralı deliğinin 1,9 mm yakınından geçiyor.** Bu, R33 ped kenarına 0,12 mm demek. Çıplak tel kullanılırsa ve bastırılırsa GND ile TDA çıkışı kısa devre olabilir. İzoleli tel zorunlu hâle geliyor.

**Değerlendirme:** Etki ölçülebilir (miliohm ve mV düzeyinde), ancak duyulabilir bir sonucu yok. Montaj maliyeti ve riski ise gerçek.

### 3.3 Fark 2: kartC'de C6'nın taşınması (tek gerçek geri adım)

| | kartA / kartB | kartC |
|---|---|---|
| U2.5 (Vs) → C6.1 iz yolu | **23,3 mm** (kuş uçuşu 15,6 mm) | **89,0 mm** (kuş uçuşu 61,6 mm) |
| C6.2 → U2.3 toprak dönüşü | 4,4 mΩ (B'de 4,0) | **23,8 mΩ** (~48 kare) |
| U2'ye en yakın HF dekuplaj | C6, 100 nF | yok. En yakını C1 (2200 µF elektrolitik), 66 mm uzakta |

- Kısmi endüktans tahmini (2 mm genişliğinde iz, L ≈ 0,2·l·[ln(2l/w)+0,5] nH): kartA'da ~17 nH, kartC'de ~88 nH. C'de C1 kolu da paralel olduğu hâlde, U2'nin gördüğü besleme endüktansı **yaklaşık 3 kat yüksek** (~45 nH'e karşı ~17 nH). 5 MHz'de bu yaklaşık 1,4 Ω'a karşı 0,5 Ω demek.
- TDA2003 uygulama devresi, 100 nF'ın 5 numaralı bacağa olabildiğince yakın konmasını ister; amaç MHz bölgesindeki parazitik salınımı önlemek. kartC'de bu kondansatör fiilen C2'ye (aynı noktadaki diğer 100 nF) paralel hâle gelmiş ve U2 için işlevini yitirmiş.
- **Gerçek etkisi:** Kesin bir salınım garantisi yok (çıkışta R27/C24 Zobel devresi var). Ancak HF salınım ya da tepe noktası riski belirgin şekilde artıyor. Uzun hoparlör kablosu ve tam seste bu, osiloskopta besleme bacağında çınlama olarak, kötü durumda ısınma, "cızırtılı" bozulma ve TDA2003'ün akım sınırına girmesi olarak görülür. A'da da C6 ideal yerde değil (23 mm), ama C'den çok daha iyi.
- C'nin bir kazancı yok: U2 bölgesinde ~5 mm² fazla bakır kalıyor, bu önemsiz.

### 3.4 Fark 3: DRU'da kaplamanın kenar boşluğu (B: 0,5 mm; A/C: 0,2 mm)

kartA/C'de "J1/J2 jak çevresi" kuralı GND bölgesini de yakaladığı için (bölge J1'in courtyard alanıyla kesişiyor) kaplama kartın üç kenarına 0,2 mm'ye kadar uzanıyor. Kart elle kesilip zımparalanırken bu kenar bakırın kalkmasına ya da çapak oluşmasına yol açabilir. Elektriksel risk yok, çünkü bu bakır GND; tehlikeli bir kısa devre de yok. B'nin 0,5 mm kuralı biraz daha toleranslı. Etki küçük, ama gerçek: üretim kolaylığında küçük bir artı. (Sinyal izlerinin kenara en yakın noktası üç kartta da aynı, 0,2 mm; bu jak ve pot sırası istisnası.)

### 3.5 Fark 4 ve 5: Q1-D izi ve R33 etiketi

Q1-D izinde 2,2 mm'lik bir kırılmanın kaldırılmasıyla uzunluk ~0,1 mm değişiyor. Elektriksel ve üretim açısından bir etkisi yok. R33'ün "Tel köprü Ø0,8" etiketi BOM'u okurken netlik sağlıyor; yalnız kâğıt üstünde bir fark.

### 3.6 Lazerle ev üretimi (Falcon 2 40 W, boya yakma ve asit)

Üç kartta da bakır geometrisi neredeyse aynı: 0,8 mm boşluk, en ince iz 1,5 mm (çoğu 2 mm), Ø3,6 mm pedler, halka genişliği ≥0,35 mm. Bunlar lazer ve aşındırma için rahat değerler. Yakılacak boya alanı (bakır olmayan alan) B'de ~155 mm² daha fazla (kenar boşluğu yüzünden; toplamın %2'sinden azı), bu önemsiz. Tek ayırt edici unsur 3.4'teki kenar boşluğu.

## 4. Kriterler, ağırlıklar ve puanlar

| Kriter (ağırlık) | Gerekçe | kartA | kartB | kartC |
|---|---|---:|---:|---:|
| Toprak dönüşü, uğultu, geri besleme (20) | Topoloji üçünde de iyi. B'nin mΩ kazancı gerçek ama duyulmaz | 17 | 19 | 17 |
| Dekuplaj ve güç katı kararlılığı (20) | C'de U2'nin yerel 100 nF'ı yok, besleme endüktansı ~3 kat | 16 | 16 | 9 |
| Diğer sinyal yolları ve yerleşim (10) | Aynı | 9 | 9 | 9 |
| Montaj rahatlığı (30) | Tel köprü sayısı ve uzunluğu, lehim noktası, hata riski. B: 5 tel, ~10 lehim, W1'de kısa devre riski | 27 | 19 | 27 |
| Lazerle ev üretimi (20) | Aynı geometri. B'de kaplama kenarda 0,5 mm | 17 | 18 | 17 |
| **Toplam (100)** | | **86** | **81** | **79** |

**Sıralama:** 1. kartA (86), 2. kartB (81), 3. kartC (79).

## 5. Üretim önerisi

**kartA'yı olduğu gibi üretin.** İsteğe bağlı küçük notlar:

1. R32 (GND tel köprüsü) zorunlu; o olmadan giriş bölgesi toprağı kopuk kalır. R33 de TDA çıkış yolunun bir parçası. Her ikisini montajda ilk iş takın.
2. İsterseniz kartB'nin `.kicad_dru` dosyasındaki "GND kaplama kenar 0,5 mm" kuralını kartA'ya alıp bölgeyi yeniden doldurabilirsiniz. Bu performansı değiştirmez, yalnız kenarda kesme payı kazandırır. Gerekli değil.
3. Regüleli bir 12 V adaptör kullanın. Toprak düşümünün uğultuya katkısı ancak regülesiz bir adaptörde fark edilebilir hâle geliyor.
4. kartB'nin tellerine gerek yok. İleride amfide (beklenmedik biçimde) toprak kaynaklı uğultu ya da distorsiyon duyulursa, aynı tel noktaları (W1–W3) sonradan izoleli tel ile eklenebilir. A'da o pedler olmadığı için bu, mevcut GND pedlerine lehimlenerek yapılır.

---
*Ekler: `_analiz/ground_out.txt` (bütün toprak senaryoları), `_analiz/*.py`, `_analiz/solve.c`, `_kopya/drc_*.json`, `_kopya/kart*.png` (B.Cu renderleri).*
