# Dumble klon amfi kartı: üretim öncesi tam durum (8 Aralık 2026)

Bu belge kendi başına okunacak şekilde yazıldı. Önceki konuşmaları görmeyen biri (başka bir oturum, başka bir hesap, başka bir asistan) yalnız bu belgeyle şu sorulara cevap verebilmeli: "en iyi kart hangisi", "lazer dosyaları hazır mı", "flaşta ne var", "basmadan önce ne yapmalıyım", "R28 neden yanar", "Osman'ın E13'ü ne", "başka sıkıntı var mı". Kısa cevaplar 1. bölümde, ayrıntılar ve gerekçeler sonraki bölümlerde.

---

## 1. Kısa cevaplar

| Soru | Cevap |
|---|---|
| En iyi üretim adayı? | **E11 = v2.5.5.** Kullanıcının kendi kartı; iki bağımsız kör incelemede önerilen kart (E9) + kullanıcının vida delikleri + alt bakırda easter egg. DRC 0 ihlal / 0 açık. |
| "En güncel hali" denince ne verilir? | **Kullanıcının kendi son kartları: E11 (üretim adayı), yanında E10 ve E12.** Osman'ın E13'ü değil (kullanıcı açıkça "E13'ü kullanıyoruz" diyene kadar). E13 yalnız "Osman'ın önerisi, kenar kararı bekliyor" diye ayrıca anılır. |
| Lazer dosyaları hazır mı? | **Evet.** E10, E11, E12 ve E13'ün dördü için de hazır ve flaşta. |
| Basmadan önce ne kaldı? | Tek karar: **kenar sorunu** (bölüm 4). E11'de iki iz ve GND kaplaması kart kenarına ~0,25 mm. Seçenekler: E13'ü bas / E11'i aynı boyda düzelt (asistanın önerisi) / E11'i olduğu gibi basıp dikkatli kes. |
| R28? | **Kullanıcı kararı (08.12): şimdilik olduğu gibi kalsın.** Kulaklık jakına yalnız kulaklık takılacak; bir sonraki revizyonda düzeltilecek (bölüm 5). |
| Kesin alınması gereken parça? | **T (gecikmeli) 1 A sigorta.** Eldeki hızlı (F) tip açılışta atabilir (bölüm 6.1). |
| Başka engelleyici sorun? | Yok. Montajda dikkat edilecek 7 madde var (bölüm 6). |

---

## 2. Proje ve dosyaların yeri

- **Proje:** 12 V gitar amfisi, "Dumble tarzı" klon. Zincir: BF245B JFET giriş katı → LM386 ön kat (DRIVE/GAIN) → ISF ton devresi → VOL → TDA2003 güç katı → 4 Ω hoparlör (+ kulaklık jakı). Besleme 12 V / 2 A adaptör, 1N5822 ters kutup diyotu, F1 sigorta.
- **Kart yapımı:** tek yüzlü (yalnız alt bakır = B.Cu), evde. Creality Falcon 2 40 W diyot lazer **bakırı kesmez**: bakıra mat siyah boya → lazer bakır OLMAYACAK yerlerin boyasını yakar (negatif + aynalı dosya) → FeCl₃ ya da persülfatla aşındırma → delme → dış hat testereyle (FR4 lazerle kesilmez). Önce küçük bir güç/hız ve ölçek denemesi yapılacak.
- **Depo:** `~/Projects/dumble-clone` (GitHub: `gokturkbabaoglu/dumble-clone`, herkese açık). Çalışılan dal `main`.
- **Kart klasörleri:** `~/Projects/dumble-clone/guncel/` (kopyalar, rahatça açılabilir) ve `kart-tasarimlari/yedekler/` (asıllar, salt okunur). Sürüm rehberi: `kart-tasarimlari/00_HANGISI_NE.md`. Yapılacaklar ve kararlar: `kart-tasarimlari/YAPILACAKLAR.md` ("EN GÜNCEL (2026-12-08)" bölümü). Dönüm noktaları: `kart-tasarimlari/DONUM_NOKTALARI.md`.
- **Lazer araçları:** `kart-tasarimlari/araclar/lazer_svg.py KART.kicad_pcb` (svg, png-1000dpi, izolasyon üretir) ve `kart-tasarimlari/araclar/lazer_tarama.py KART.kicad_pcb` (tarama üretir). İkisi de çıktıyı KiCad dosyasının yanındaki `lazer/` klasörüne yazar. KiCad'in Python'u (pcbnew) ile çalışır. Önizleme aracı: `araclar/lazer-onizleme.html` (flaşın kökünde de var).
- **Sürüm adlandırması:** v0.x eski kartlar, v1.x asistanın otomatik yerleşimleri, v2.x elle çizilen kart. E numaraları elle kartın kilometre taşları (E7 = kullanıcının son el çizimi, E8 = ortak model, E9 = E7 + C6 U2'nin yanında).

---

## 3. Elimizdeki kartlar

Hepsi aynı şema ve parça listesi. Bütün izler alt bakırda, 2,0 mm.

| Kart | Sürüm | Ne | Ölçü | Durum |
|---|---|---|---|---|
| **E11** | v2.5.5 | E9 + vida delikleri + easter egg | 178,00 × 98,20 mm | **Üretim adayı.** Lazer hazır, flaşta. `guncel/1_v2.5.5_E11_E9-vida-delikleri-easter-egg/` |
| E12 | v2.6.1 | E8 tabanlı (ortak model, 3 GND teli) + aynı ekler | 178,00 × 98,20 | Lazer hazır, flaşta. `guncel/2_…` |
| E10 | v2.5.4 | E7 tabanlı (kullanıcının son el çizimi) + aynı ekler | 178,00 × 98,20 | Lazer hazır, flaşta. `guncel/3_…` |
| **E13** | v2.5.6 | **Osman'ın.** E11 + alt ve sağ kenar +1 mm + `.kicad_dru` düzeltmesi | **179,00 × 99,20** | Yan dalda, `main`'de YOK. Lazer çıktıları 08.12'de üretildi, flaşta. |
| v12-final, v7, v14 | v1.x | Eski otomatik yerleşimler | — | Yalnız karşılaştırma için (`guncel/4–6`). |

**Ortak ekler (E10/E11/E12/E13):**
- Vida delikleri kullanıcının elle koyduğu yerlerde: MH1 (38/33), MH2 (109,1/32,9), MH3 (194,2/32,8), MH4 (38,1/74,7), MH5 (206,95/62,9). **Bunlar kullanıcı kararı; yeniden taşınmaz.**
- Easter egg alt bakırda (grup `kirik_gitar_easter_egg`): sapı kırık Les Paul silueti (35 mm, sol üstte MH1–MH4 arasında) + GND'ye oyulmuş "hope this outlives / ur guitar" yazısı (harf 3 mm). Bakır tarafından düz okunur, bu yüzden parça tarafı (aynasız) görüntüde ters görünür; bu doğru.
- Delikler (dördünde aynı): 0,8 mm ×132, 1,0 ×2, 1,1 ×5, 1,15 ×5 (E12'de 11; 1,2 ucu kullanılabilir), 1,2 ×4, 1,3 ×18, 1,6 ×7, 2,3 ×3, 3,2 ×5 (vida).

**Neden E11?** 4 Aralık'taki iki bağımsız kör incelemede E9 (= E7 + yalnız C6'yı U2'nin yanına taşımak) 86 puanla birinci oldu (E8 81, E7 79). İkinci bir kör testte E8 öne geçti (E8 81, E9 76), ama kullanıcı E9 tabanlı E11'i üretim adayı olarak seçti ve flaşa koydu. E11 = E9 + vida delikleri + easter egg; iz ve parça farkı yok.

---

## 4. Kenar sorunu (basmadan önceki tek karar)

### 4.1 Ne var?
Osman 4 Aralık'ta E11'i istisnasız sıkı kurallarla test etti. Asistan 8 Aralık'ta E11 dosyasında kendisi ölçtü (pcbnew ile, iz kenarından kart kenarına) ve bulgu doğrulandı:

| Ne | Kart kenarına mesafe | Kural |
|---|---|---|
| C10 ağı izi, pot sırasının altında (x 37–91) | **~0,25 mm** (alt kenar) | ≥ 1 mm |
| RV2 çıkışı izi `Net-(RV2-Pad2)`, pot sırasının altında (x 129–158) | **~0,25 mm** (alt kenar) | ≥ 1 mm |
| J2.S izi (kulaklık jakı gövdesi) | 0,75 mm | ≥ 1 mm |
| GND kaplama | sol / sağ / alt kenarda **0,25 mm**, üstte 0,55 | ≥ 1 mm |

**Risk:** kart kenarı testereyle kesilip eğelenirken bu izler kesilebilir ya da incelir; lazer/aşındırma toleransında kenar bakırı kopabilir.

**Neden oldu?**
- Pot pedlerinin alt ucu ile kenar arası 3,0 mm. 2,0 mm iz + 0,8 boşluk + 1,0 kenar için 3,8 mm gerekiyor. Bu madde `YAPILACAKLAR.md`'de 3 Aralık'tan beri vardı ("pot sırası altındaki izleri kenardan en az 1 mm içeri al"), E11'de yapılmamıştı.
- GND kaplamanın kenara yaklaşması **gizli bir kural hatası:** `amfi_yeni.kicad_dru` dosyasındaki "On panel jak cevresi kenar" istisnası `A.intersectsCourtyard('J1')` koşuluyla yazılmış. Kaplama J1'e değdiği için istisna **bütün GND kaplamasına** uygulanıyor ve kaplama her kenarda 0,2 mm'ye kadar doluyor. Kartın kendi kurallarıyla yapılan DRC bunu GÖSTERMEZ (0 ihlal çıkar). Düzeltme: koşula `&& A.Type != 'Zone'` eklemek.

### 4.2 Seçenekler

1. **E13'ü bas (Osman'ın düzeltmesi).** Alt kenar +1 mm (pot altı izler kenara 1,2 mm, genişlik 2,0 mm korunuyor), dru düzeltildi (kaplama her yerde ≥ 1 mm), sağ kenar +1 mm. Sağ kenarın uzamasının sebebi: kaplama geri çekilince LED D2'nin GND adası koptu; o ada hoparlör iziyle çevrili ve ana kaplamaya tek yolu P5'in yanından sağ kenar boyunca giden şeritti, kenar uzayınca şerit 1,5 mm'ye çıktı (alternatif: P5'i 1 mm sola kaydırmak). Parçalar, izler ve şema aynı. DRC kendi kurallarıyla 0/0.
   - Eksi: kart 179,00 × 99,20 mm → 100 × 200 mm plakette 100 mm kenarda her iki yanda yalnız **~0,4 mm** pay (E11'de ~0,9). Ayrıca potlar, jaklar ve LED artık kenardan 1 mm içeride: ön panele oturuşu prova edilmeli.
2. **E11'i aynı boyda düzelt (asistanın önerisi).** E11'in bir kopyasında pot altındaki iki izi yalnız o bölümde incelt ya da biraz yukarı kaydır, dru istisnasını düzelt, kaplamayı yeniden doldur, DRC, sonra lazer dosyalarını yeniden üret. Kart 178 × 98,2 kalır, plaket payı korunur. E11'in kendisi ve yedekleri değişmez; yeni sürüm numarası alır.
   - Osman'ın raporundaki benzer seçenek: pot altı izleri 1,2 mm'ye inceltip E11 boyunda kalmak.
3. **E11'i olduğu gibi bas.** Dış hattı çizginin biraz dışından kes, dikkatlice eğele. Risk kullanıcıda.

**Karar kullanıcının. 8 Aralık itibarıyla henüz verilmedi.**

---

## 5. R28 ve kulaklık jakı (J2)

### 5.1 Devre
```
amfi çıkışı (SPK, C25'ten sonra) ──┬── J2 uç ve halka (T+R) ──┐
                                   │                          kulaklık (stereo fişte 16 Ω, tek kulak 32 Ω)
                                  R28 10 Ω                    │
                                   │                          │
                                   ├── J2 gövde (S) ──────────┘   ← gövde GND'de DEĞİL, R28/R29 orta noktasında
                                  R29 330 Ω
                                   │
                                  GND
```
- Fiş takılınca jakın kesici kontağı (J2.TN → TB2) hoparlörü devreden çıkarır.
- Kulaklık R28'e paralel kalır. Çıkışın çoğu R29 üzerinde düşer, kulaklığa küçük bir pay kalır: **yaklaşık −33 dB** (32 Ω), stereo fişte iki kulak paralel 16 Ω olduğu için yaklaşık −35 dB. Bu bilinçli bir tasarım seçimi (kulak korunsun diye); Micro-Cap modelinde de aynı. Bir eşleşme hatası değil.
- **Normal kulaklıkta hiçbir sorun yok.**

### 5.2 Ne zaman yanar?
J2'ye kulaklık yerine **kendi toprağı olan bir cihaz** takılırsa (ses kartı, şarjdaki laptop, kayıt cihazı, mikser) ve o cihazın toprağı amfinin GND'sine **başka bir yoldan da** bağlıysa, jakın gövdesi fiilen GND'ye kısa devre olur:
```
SPK ── R28 10 Ω ── J2 gövde ══ cihazın toprağı ══ (ikinci yol) ══ amfi GND
```
- R29 devreden çıkar; amfi doğrudan R28'i (10 Ω) sürer.
- Tam seste çıkış ≈ 3,3 V rms → R28'de 3,3² / 10 ≈ **1,1 W**. 1/4 W direnç birkaç saniyede aşırı ısınır, yanar. (Osman'ın hesabı; simüle edilmedi. Normal hoparlör modunda R28'de ≈1 mW harcanır.)
- Karşı cihaz zayıflatılmamış tam amfi çıkışını alır: hat girişinde bozuk ses, mikrofon girişi için çok yüksek seviye.
- **"İkinci yol" örnekleri:** amfi ile laptop aynı topraklı prizden besleniyor; amfi ile ses kartı başka bir kabloyla da bağlı; gitar girişine ses kartıyla toprağı ortak bir pedal bağlı. Amfi tamamen yalıtılmış (topraksız) bir 12 V adaptörle çalışıyor ve başka bağlantı yoksa kısa devre olmaz. Ama kayıt yaparken bu yol çok kolay oluşur.

### 5.3 Çözüm seçenekleri (ileride, revizyonda)
- (a) J2'yi "yalnız kulaklık" diye etiketle; kayıt için hoparlör çıkışından ayrı bir yük/DI kullan.
- (b) R28'i 2 W direnç yap. Bakır değişmez, yalnız gövde büyür; kartta yer ölçülmeli. Yanma riski kalkar, karşı cihaz yine tam seviye alır. (Asistanın önerisi.)
- (c) Klasik L-pad: J2 gövdesi doğrudan GND, seri direnç çıkış ile uç arasında, şönt direnç uç ile GND arasında. Şema değişir (proje kuralı: şema ve parça listesi değiştirilmez, ancak kullanıcı karar verirse); 10 Ω seri çok yüksek seviye verir, yeniden boyutlanmalı.

**KARAR (kullanıcı, 08.12): R28 şimdilik olduğu gibi kalsın, J2'ye yalnız kulaklık takılacak; bir sonraki revizyonda düzeltilecek.**

---

## 6. Montajda dikkat edilecekler (E11 için de E13 için de geçerli)

Kaynak: Osman'ın bağımsız devre testi (`DEVRE_TESTI_ngspice.md`, ngspice ile KiCad netlistinden, Micro-Cap sonuçlarıyla karşılaştırmalı) ve kart testi (`KART_TESTI_E11.md`). İkisi de yalnız depoda, yan daldaki `kart-tasarimlari/degerlendirme/2026-12-04_bagimsiz-test/` klasöründe (flaşta yok). Netlist eşliği tam: KiCad ile Micro-Cap arasında değer ya da bağlantı farkı yok; PCB ped ağları netlistle birebir aynı.

### 6.1 Sigorta: T (gecikmeli) 1 A al (önemli)
- Eldeki F1 hızlı (F) tip (README "1 A normal (hızlı)" diyor). `YAPILACAKLAR.md` zaten gecikmeli (T) 1 A istiyor.
- ngspice'ta 0 → 12 V açılışta ani akım: kaynak direnci 0,05 Ω'da tepe 58 A (I²t 1,09 A²s), 0,2 Ω'da 33 A (0,63), 0,5 Ω'da 18 A (0,34). 5×20 mm hızlı 1 A sigortanın erime I²t'si tipik birkaç 0,1 A²s → açılışta atabilir (üretici tablosuyla doğrulanmadı).
- Sürekli akım sorun değil: ortalama en fazla ≈ 0,59 A (sert kırpmada), temiz tam güçte 0,37–0,49 A. 12 V / 2 A adaptör yeterli.

### 6.2 Q1 BF245B bacak yönü (kritik)
- KiCad ayak izi `TO-92_Inline_Wide`, sembol `Q_NJFET_GSD`: ped 1 = G, ped 2 = S, ped 3 = D (düz yüz +y tarafında, düz yüze bakınca ped 1 solda).
- NXP/Philips BF245 veri sayfası: 1 = drain, 2 = source, 3 = gate. Fairchild/onsemi kopyası "G S D" diye etiketli. Yani parçanın üreticisine göre D ile G yer değiştirebilir; S her ikisinde de ortada.
- E11'de yön işareti yok (yalnız E8'de "düz yüz →" vardı); ev yapımı kartta serigrafi de olmayacak.
- **Yapılacak:** takmadan önce multimetrenin diyot kademesiyle gate'i bul. G→S ve G→D yönünde ≈ 0,6–0,7 V iletim görülür; D↔S iki yönde de birkaç yüz Ω gösterir. Gate bacağı `Net-(Q1-G)` pedine (R5/R6 tarafı) gelecek. Yanlış çıkarsa transistörü 180° çevirmek yeter.

### 6.3 J1 giriş jakı (6,35 mm mono, kesicili) bacakları
- Ayak izi: S = ön (7,5 mm, 2,5 mm kaçık), TN = 15 mm, T = 22,5 mm. Satıcı görseli stereo sürüme ait; mono 3 bacaklı sürümde hangi bacağın uç, hangisinin kesici olduğu belgede yok.
- **Yapılacak:** lehimlemeden önce ölç. Fiş yokken T ile TN kısa devre olmalı; fiş takılıyken fişin ucu T bacağıyla süreklilik göstermeli. Ters olursa ses gelmez, hasar olmaz.

### 6.4 U2 (TDA2003) altına 100 nF
- Besleme dekuplajı uzak: U2'ye mesafe C24 8,2 mm, R27 15,8, C6 20,8, C23 23,8, C1 31,8, C7 45,3 mm.
- **Yapılacak:** bakır tarafta U2.5 (V12) ile U2.3 (GND) arasına doğrudan 100 nF seramik (ör. 1206 SMD ya da kısa bacaklı disk).
- TDA2003 bacakları: 1 = giriş (TIN), 2 = eksi giriş (TNEG), 3 = GND, 4 = çıkış (TOUT), 5 = V12.

### 6.5 TDA2003 soğutucusu
- En kötü kayıp ≈ 2,15–2,17 W (hesap ve ngspice aynı). Rth j-c 3 °C/W.
- Kutu içi 40 °C'de: Tj ≤ 150 °C için soğutucu + ara yüz ≤ ~47 °C/W; Tj ≤ 110 °C payı için ≤ ~28 °C/W. Klips soğutucunun Rth'si bilinmiyor (genelde 20–30 °C/W).
- U2 çevresi dar: gövde üst kenara ~5 mm, R33 0,7 mm, C24 2,8 mm, MH3 6,8 mm yanında. **Gerçek soğutucuyla prova et**, termal macun kullan, kutuda hava payı bırak. TDA2003'te ısıl koruma var; gitar sinyalinin ortalama gücü sinüsten düşük.

### 6.6 C22 yönü (düşük risk)
- C22 (1 µF elko) + ucu TDA2003 pin 1'de. Modelde pin 1 ≈ 1,30 V'ta; gerçek çipin pin 1 DC değeri doğrulanamadı.
- **Yapılacak:** kart çalışınca pin 1'i ölç. Negatif çıkarsa C22'yi ters çevir ya da bipolar koy. Ters gerilim en fazla birkaç yüz mV.

### 6.7 Delme
- U1 (LM386, DIP-8), TR1 (trimer) ve D2 (LED) 2,54 mm aralıklı; oval pedlerin kısa kenarı 1,6 mm, 0,8 mm delikle bakır halka yalnız **0,4 mm**. Matkap kayarsa halka kopabilir.
- **Yapılacak:** "delikli" lazer dosyalarını kullan (her ped ortasında 0,6 mm nokta: bakır orada da aşınır, matkap ucu oturur), yavaş del.

### 6.8 İsteğe bağlı: bas sesi
- TDA katının alt kesimi 1/(2π·2,2 Ω·470 µF) ≈ 154 Hz (ngspice 158 Hz). Değerler TDA2003 datasheet uygulama devresiyle aynı; hata değil, ama gitar için yüksek.
- C23 470 µF → 1000 µF: alt kesim 76 Hz (82 Hz E telinde −2,7 dB). 2200 µF: 41 Hz. 470 µF'ta 82 Hz'de −6,7 dB.

### 6.9 Bilgi: beklenen güç ve doğrulanmayanlar
- Tam güç (model): ≈ 2,5 W temiz, ≈ 3,4 W %10 THD (4 Ω). Gerçek değer ölçülmeli; modelin 12 V'taki satürasyonu doğrulanmadı.
- Gerilim/güç sınırları uygun: elkolar 25 V (en yüksek düğüm ≈ 11,8 V), dirençler 1/4 W yeterli (R28 hariç, bölüm 5), 1N5822 yeterli.
- Doğrulanmayanlar: BF245B Fairchild pin numaralandırması, J1 mono T/TN, SW1'in gerçekten ON-OFF-ON olup olmadığı, TDA2003 pin 1 DC'si ve gerçek gücü/kararlılığı, soğutucu Rth, hızlı sigorta I²t, gürültü, film/seramik kondansatör gerilim değerleri.
- Bilinen ve zararsız: U2 bacak arası 0,76 mm (TO-220-5 standardı); J2.RN (boşta bacak) ile C25 ağı arası 0,29 mm (RN bağlantısız, kısa devre olsa da etkisiz); easter egg harf adaları GND'ye 0,6 mm (yalnız süs). Güç izleri eski kurala göre 2,5 mm olmalıydı; kullanıcı 02.12'de "hepsi 2,0" kararı verdi (ortalama akım ≤ 0,6 A, 2,0 mm yeterli). Boğumlar: V2 ve `Net-(P2-Pin_1)` 1,85 mm, `Net-(U1-BYPASS)` 1,6 mm. Kartta via yok, üst yüz teli yok; R32 ve R33 kart üstü atlamalar (R33 = 0,8 mm bakır tel, hoparlör yolunda, tepe ≈ 1,2 A).

---

## 7. Lazer dosyaları ve flaş

### 7.1 Flaş
SanDisk USB bellek, etiketi **"sandisk"** (58,7 GB; Linux'ta `/run/media/gokturk/sandisk`). **Disk adına (sdX) göre değil etikete göre seçilir. WD 1 TB "Yeni Birim" diskine asla dokunulmaz.**

Kökte:
- `E10_v2.5.4_E7-tabanli-vida-easter-egg/`
- `E11_v2.5.5_E9-tabanli-vida-easter-egg/` ← üretim adayı
- `E12_v2.6.1_E8-tabanli-vida-easter-egg/`
- `E13_v2.5.6_E11-tabanli-kenar-duzeltmesi_Osman/` ← 08.12'de eklendi (55 dosya, sha256 doğrulandı)
- `BOYUTLAR.txt` (ölçüler, delik tablosu; E13 bölümü 08.12'de eklendi), `WINDOWS_LAZER_ADIMLARI.txt` (Windows'ta lazer programıyla adım adım), `lazer-onizleme.html` (SVG'yi sürükle-bırak önizleme ve süre tahmini).

Her kart klasöründe: KiCad dosyaları (`amfi_yeni.kicad_pcb/.kicad_sch/.kicad_pro/.kicad_dru`, ayak izi kütüphanesi `amfi_yeni.pretty`), `SURUM_NOTU.txt`, `DURUM.txt`, `DRC_raporu.txt`, `netlist.net` ve `lazer/`.

### 7.2 `lazer/` içeriği (her kartta aynı biçim)
Adlar: **negatif** = bakır OLMAYAN yer siyah (boya yakma; siyah = lazer yakar). **pozitif** = bakır siyah (toner transfer / kontrol). **aynalı** = bakır yüzünden bakış → **LAZER İÇİN BU** (kart bakır yüzü yukarıda). **aynasız** = parça yüzünden bakış (KiCad'deki gibi). **delikli** = ped ortalarında 0,6 mm nokta (matkap kılavuzu).

| Klasör | Ne | Programda mod |
|---|---|---|
| `svg/` | dolu şekiller, çizgi (stroke) yok; 8 dosya (neg/poz × aynalı/aynasız × delikli/deliksiz) | DOLGU / Fill |
| `png-1000dpi/` | aynı 8 görsel, 1 bit, 1000 dpi | Fill (resim) |
| `izolasyon/` | bakır kenarından dışa 0,1 mm arayla 10 halka (~1 mm boşluk açar); geniş boş alanlar boyalı kalır (zararsız bakır adacık) | ÇİZGİ / Line; en kısa süre |
| `tarama/` | yakılacak alan 0,1 mm arayla yatay çizgilerle dolu + bakır çevresinde 1 kontur; çizgiler bakır kenarından 0,05 mm içeride durur. 7 Aralık'ta eklendi çünkü kullanıcının lazer programı dolu SVG'yi yalnız kenarından çizdi (Line gibi davrandı). | Line (her programda çalışır) |

**Öneri:** `tarama/negatif-aynali-delikli-tarama.svg` (Line). Alternatifler: `svg/negatif-aynali-delikli.svg` (Fill) ya da `izolasyon/izolasyon-aynali.svg` (Line).

### 7.3 Ölçüler
| | E10 / E11 / E12 | E13 |
|---|---|---|
| Kart | 178,00 × 98,20 mm | **179,00 × 99,20 mm** |
| PNG | 7008 × 3867 px @ 1000 dpi | 7048 × 3906 px @ 1000 dpi |
| 100 × 200 plakette 100 mm kenar payı | her yanda ~0,9 mm | her yanda **~0,4 mm** |
| İzolasyon çizgisi toplamı | E11 38,7 m, E12 38,3 m, E10 38,7 m | 38,3 m |
| Tarama çizgisi | ~40 m | 39,5 m (delikli 40,0 m) |

- Programda dosya bu boyutta görünmeli. Görünmüyorsa oran kilidi açık kalmadan genişliği yaz (178 ya da 179 mm), yükseklik kendiliğinden gelmeli. PNG'de program dpi'yi okumazsa dpi = 1000 gir.
- Lazerden sonra dış hattı kumpasla ölç: 178,0 × 98,2 (E13: 179,0 × 99,2) çıkmalı. Sapma varsa (ör. 177) programın ölçek ayarı kaymıştır.
- Süre tahmini (BOYUTLAR.txt): izolasyon 3000 mm/dk'da ~13 dk; Fill tarama 0,08 mm satır, 3000 mm/dk, iki yönlü ~75 dk. Yakılan alan ~40 cm² (kartın ~%23'ü).
- Kullanıcının lazeri Linux'ta çalışmayan bir programla sürülüyor; Windows adımları flaşta.

### 7.4 E13 lazer çıktıları nerede üretildi?
`kart-tasarimlari/deney/v2.5.6_E13_lazer_2026-12-08/` (git dışı, `deney/` klasörü gitignore'da). E13 yan daldan buraya `git archive` ile çıkarıldı, `lazer_svg.py` ve `lazer_tarama.py` ile üretildi, sonra flaşa kopyalandı. Önizlemede kenar boyunca her yerde boş şerit görüldü (E11'deki kenara yapışık GND yok).

---

## 8. Git ve GitHub durumu (8 Aralık 2026)

- `main` = `cb3aa77` (7 Aralık, "Lazer çıktıları: E10/E11/E12 SVG/PNG/izolasyon + tarama"), yerel ve GitHub aynı. 92 commit.
- **Osman'ın PR #15'i** ("E13: E11 kenar düzeltmesi + bağımsız kart ve devre testi", GitHub kullanıcısı `osmanevski`, commit `41362bf`, 4 Aralık): kullanıcının isteğiyle `main`'e DEĞİL, ayrı bir dala birleştirildi. Bunun için `main`'den (`cb3aa77`) `osman/v2.5.6_E13-kenar-duzeltmesi` dalı açıldı, PR'ın hedefi o dala çevrildi ve birleştirildi (merge `0b7db0c`, 8 Aralık). GitHub'da PR "Merged" görünür. Yerelde de aynı adlı izleyen dal var; çalışılan dal `main`.
  - PR yalnız yeni dosya ekler (40 dosya: `guncel/0_v2.5.6_E13_E11-kenar-duzeltmesi/` ve `kart-tasarimlari/degerlendirme/2026-12-04_bagimsiz-test/`) ve `guncel/OKU_BENI.txt`'e 3 satır ekler. Kullanıcının hiçbir dosyasını değiştirmez; `main` ile çakışma yok.
  - E13'ü benimsemek = bu dalı `main`'e birleştirmek. E13'ün `0_` önekiyle `guncel/` listesinde en üstte görüneceğine dikkat; o zamana kadar "en güncel" = E11.
  - E13'e `main`'i bozmadan bakmak: `git archive origin/osman/v2.5.6_E13-kenar-duzeltmesi guncel/0_v2.5.6_E13_E11-kenar-duzeltmesi | tar -x -C HEDEF` ya da `git switch osman/v2.5.6_E13-kenar-duzeltmesi` (önce KiCad kapatılmalı; geri dönmek için `git switch main`).
- Arşiv dalları: GitHub'da 15 adet `eski/…` dalı (v0.2.0 ×9, v0.3.0, v0.4.0, v0.4.1, v0.5.0 ×2, v1-v2_kart-v6-kalin-yol). Hepsi `main`'in geçmişinde; yalnız arşiv.
- PR'lar: #1–#14 kullanıcının, hepsi `main`'e birleşmiş (9–20 Kasım); #15 Osman'ın, yan dala.
- Commit'lenmemiş: `kart-tasarimlari/YAPILACAKLAR.md` (08.12 notları) ve bu belge.
- Depo haritası (görsel, yalnız kullanıcıya açık): https://claude.ai/artifact/TeXzf7LRbJyL2Q2oZwLXt6

---

## 9. Sıradaki adımlar

1. **Kenar kararı** (bölüm 4): E13 / E11'i aynı boyda düzelt / olduğu gibi bas.
   - E13 seçilirse: plaket payını (~0,4 mm) ve ön panel oturuşunu kontrol et; istenirse yan dal `main`'e birleştirilir.
   - E11 düzeltilecekse: E11'in kopyasında yapılır (asıl ve yedekler değişmez), yeni sürüm (v2.5.7 gibi) + DRC + lazer + flaş.
2. **T 1 A sigorta** al.
3. Küçük bir parçada lazer güç/hız denemesi ve "50 mm kumpasla ölç" ölçek testi.
4. Boyama → lazer (negatif, aynalı, delikli; tercihen tarama dosyası) → aşındırma → delme (0,6 mm kılavuz noktalarıyla) → testereyle dış hat → kumpasla ölçü kontrolü.
5. Montaj: Q1 gate'ini ölç (6.2), J1 bacaklarını ölç (6.3), U2 altına 100 nF (6.4), soğutucu provası (6.5), isteğe bağlı C23 1000 µF (6.8).
6. İlk çalıştırma: TDA2003 pin 1 DC'sini ölç (6.6), çıkış gücünü ölç.
7. Sonraki revizyonda: R28 / kulaklık jakı (bölüm 5), Q1 için yön işareti.

---

## 10. Kalıcı kurallar (kullanıcının koyduğu, değişmeyen)

- Şema ve parça listesi değişmez (kullanıcı ayrıca karar vermedikçe).
- Tek yüzlü, yalnız B.Cu; lazer boya yakma + asit, çıktılar negatif + aynalı.
- Bütün izler 2,0 mm (02.12 kararı; güç izleri dahil). Boşluk ≥ 0,8 mm, tercihen 1 mm+. Kart kenarına ≥ 1 mm. 1,5 mm altında bakır özellik olmasın (GND kaplama dahil). Pedler olabildiğince büyük; DIP/opamp gibi sık bacaklılarda oval ped 1,6 × 3,6, TDA2003 ped 2,6 × 3,4.
- Atlama telleri az, kısa, düz, tek parça ≤ 25 mm, parçaların üstünden/altından geçmez.
- Hiçbir kenar 190 mm'yi geçmez. Ön panel sırası ve X konumları korunur.
- Elle çizim kullanıcınındır: asistan istenmeden parça yerleştirmez, yönlendirmez, vida deliklerini taşımaz. Her değişiklik kopyada yapılır, asıl ve yedekler korunur.
- Asıllar `yedekler/` içinde salt okunur; çalışılacak kopya `guncel/` ya da `deney/` içinde.
