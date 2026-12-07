# 12 V gitar amfisi: bağımsız devre doğrulaması (E11 = v2.5.5)

Tarih: 4 Aralık 2026 · Araç: ngspice (Mac mini, `ngspice -b`, `ngbehavior=psa`)
Kaynak: bu repo, `guncel/1_v2.5.5_E11_E9-vida-delikleri-easter-egg/netlist.net`
Çalışma dosyaları: `devre-ngspice/` (netlist üretici `gen.py`, modeller `models.lib`, ngspice devresi). Ara çıktılar (runs/, 69 MB) eklenmedi.

**Kapsam notu.** ngspice'ta Göktürk'ün modelleri kullanıldı: BF245B_DS, LM386EE ve TDA2003_DS. Bu yüzden ngspice ile Micro-Cap'in uyuşması iki şeyi kanıtlıyor: KiCad netlisti Micro-Cap şemasıyla aynı devre, ve Micro-Cap koşuları doğru kurulmuş. **Modellerin gerçek parçaya ne kadar uyduğunu kanıtlamıyor.** Model kaynaklı belirsizlikler ayrıca işaretlendi. Kartta ölçülmeden kesinleşmez.

---

## 0. Bulgular (önem sırasına göre)

### KRİTİK

**K1. Q1 BF245B bacak yönü montajda yanlış takılabilir. E11'de yön işareti yok.**
- Netlistte sembol `Q_NJFET_GSD`: ped 1 = G, ped 2 = S, ped 3 = D (`netlist.net`, Q1 bloğu satır 2342; ağlar satır 6122 `Net-(Q1-D)` ve 6143 `Net-(Q1-G)`).
- Footprint `TO-92_Inline_Wide`'da ped 1 (0;0), ped 2 (2,54;−2,54), ped 3 (5,08;0). Düz yüz çizgisi +y tarafında. Bu KiCad standardı: düz yüze bakıldığında ped 1 solda.
- NXP/Philips BF245A/B/C veri sayfası: 1 = drain, 2 = source, 3 = gate (düz yüz önde, soldan). Fairchild/onsemi kopyasının paket çizimi "G S D" diye etiketli. Numaralandırma yönünü bu oturumda doğrulayamadım.
- Sonuç: NXP tipi bir parça footprint'in çizdiği yönde (düz yüz +y) takılırsa D ile G yer değiştirir ve giriş katı çalışmaz. S her iki üreticide de ortada, yani doğru takmak için transistörü 180° çevirmek yeter.
- Bu uyarı repoda zaten var (`kart-tasarimlari/YAPILACAKLAR.md:20`, `degerlendirme/PUANLAMA_2026-12-03.md:60`). Ama "düz yüz →" işareti yalnız E8'de; E11'in `.kicad_pcb` dosyasında yok (grep "düz" boş). Ev yapımı tek yüzlü kartta zaten serigrafi de olmayacak.
- **Öneri:** takmadan önce multimetrenin diyot kademesiyle gate'i bul. G→S ve G→D yönünde ≈0,6–0,7 V iletim görülür; D↔S iki yönde de birkaç yüz Ω direnç gösterir. Gate bacağı `Net-(Q1-G)` pedine (R5/R6 tarafına) gelecek.

### ÖNEMLİ

**Ö1. Kulaklık jakının sleeve'i toprakta değil. Topraklı bir cihaza bağlanırsa zayıflatma kalkar ve R28 aşırı ısınır.**
- J2'de T ve R `Net-(C25-Pad2)`'ye (amfi çıkışı), S ise `Net-(J2-PadS)`'e (R28/R29 orta noktası) bağlı (`netlist.net:5953`, `:6026`).
- Kulaklık R28 (10 Ω) ile paralel, R29 (330 Ω) üzerinden toprağa bağlanıyor. Micro-Cap modeli de aynı topolojide (`amfi_tasarim.cir:2369`, RHP SPK–HPS arasında). Yani bu bir eşleşme hatası değil, tasarım seçimi.
- Normal kulaklıkta sorun yok:
  - Zayıflatma ≈ −33 dB (32 Ω) / −35 dB (stereo fişte iki kulak paralel, 16 Ω).
  - Seviyeler Micro-Cap'in 6b sonucuyla tutarlı.
- Risk, J2'ye kulaklık yerine kendi toprağı olan bir cihaz takılınca doğuyor (ses kartı, kayıt cihazı, PC'ye bağlı mikser): sleeve toprağa kısalır.
  - T çıkışı tam güç amfi seviyesini (≈3,3 V rms) karşı cihaza verir.
  - R28 tam çıkışa paralel kalır: 3,3² / 10 ≈ **1,1 W**, 1/4 W direnç yanar.
  - Bu hesapla bulundu, simüle edilmedi.
- **Öneri:** ya J2'yi "yalnız kulaklık" diye etiketle, ya da klasik L-pad'e geç: S = GND, seri direnç çıkış ile T/R arasında, şönt direnç T–GND. Klasik L-pad'de seri direncin yeniden boyutlanması gerekir; 10 Ω seri çok yüksek seviye verir. Bu bir tasarım kararı, Göktürk'e bırakıldı.

**Ö2. TDA katı 154 Hz'in altını kesiyor. Micro-Cap bulgusu ngspice'ta da aynen çıktı.**
- TDA katı kazancı 1 + R25/(R26 + 1/jωC23) olduğu için −3 dB noktası 1/(2π·2,2 Ω·470 µF) ≈ 154 Hz.
- ngspice, SPK/TIN oranı üzerinden:

| C23 | Alt −3 dB | 82 Hz (E teli) | 100 Hz |
|---|---|---|---|
| 470 µF (kartta) | 158 Hz | −6,7 dB | −5,3 dB |
| 1000 µF | 76 Hz | −2,7 dB | −1,9 dB |
| 2200 µF | 41 Hz | −0,8 dB | −0,5 dB |

- Değerler datasheet uygulama devresiyle aynı (R1 = 220 Ω, R2 = 2,2 Ω, C2 = 470 µF). Yani hata değil, datasheet'in bas kesimi; gitar için yüksek. Kesimin bir kısmı bilinçli tutulabilir (gitar hoparlörü, 4 Ω 6,5").
- C23 üzerinde DC ≈ 5,6 V. 1000 µF / 10–16 V bir elko yeterli.
- Footprint `CP_Radial_D8.0mm_P3.50mm`. 1000 µF / 10 V 8 mm çapta bulunur, 2200 µF büyük olasılıkla sığmaz. Parça ölçüsü doğrulanmadı.

**Ö3. Sigorta: alınan F1 hızlı (F) tip. Açılış ani akımı onu attırabilir.**
- README:152 "1 A normal (hızlı)" diyor; YAPILACAKLAR:20 gecikmeli (T) 1 A istiyor.
- ngspice'ta besleme 0 → 12 V basamak olarak verildi (sigorta ≈0,1 Ω, kaynak direnci değişken):

| Kaynak direnci | Tepe akım | I²t (60 ms) |
|---|---|---|
| 0,05 Ω | 58 A | 1,09 A²s |
| 0,2 Ω | 33 A | 0,63 A²s |
| 0,5 Ω | 18 A | 0,34 A²s |

- 5×20 mm hızlı 1 A sigortaların erime I²t'si tipik olarak birkaç 0,1 A²s mertebesinde. Üretici tablosuyla doğrulanmadı.
- Gerçek adaptörün iç direnci, kablosu ve akım sınırı tepeyi düşürür; yine de sınırda.
- Sürekli akım sorun değil (aşağıda 4. bölüm): en fazla ≈0,59 A ortalama (sert kırpmada).
- **Öneri:** T1A takılsın.

**Ö4. TDA2003 soğutucusu: en kötü kayıp ≈2,2 W.**
- Hesap (sinüs, B sınıfı): Vs²/(2π²·RL) = 11,7² / (2π²·4) = 1,73 W. Boşta kayıp 11,7 V × 36 mA = 0,42 W. Toplam ≈ **2,15 W**.
- ngspice (TDA2003_DS modeli, doğrudan TDA girişine 1 kHz sinüs) aynı sonucu verdi. En büyük Pd = **2,17 W**, 1,5–2 W çıkış gücü bölgesinde. Daha sert kırpmada Pd düşüyor: 3,5 W çıkışta 1,92 W, kare dalgada 1,79 W.
- Isıl hesap:
  - Rth j-c = 3 °C/W (ST datasheet, arama özetinden; PDF okunamadı).
  - Kutu içi 40 °C, Tj ≤ 150 °C için soğutucu + ara yüz ≤ ≈ 47 °C/W yeter.
  - Tj ≤ 110 °C payı için ≤ ≈ 28 °C/W.
- Klips soğutucunun (`parca-gorselleri/08_TDA2003_klips_sogutucu.png`) Rth değeri bilinmiyor; doğrulanmadı. Bu tipler genelde 20–30 °C/W civarında.
- Gitar sinyalinin ortalama gücü sinüsten düşük ve TDA2003'te ısıl koruma var. Yine de termal macun kullanılmalı ve kutu içinde hava payı bırakılmalı.

**Ö5. J1 (6,35 mm mono, kesicili) bacak görevleri doğrulanamadı.**
- Footprint: S = ön (7,5 mm, 2,5 mm kaçık), TN = 15 mm, T = 22,5 mm.
- Satıcı görseli stereo sürüme ait (`parca-gorselleri/02_...`). Mono 3 bacaklı sürümde ortadaki ile arkadakinin hangisinin uç kontağı, hangisinin kesici olduğu belgede yok.
- Ters çıkarsa fiş takılınca uç kontağı GND'ye bağlı kalır: ses yok, ama hasar da yok.
- **Öneri:** lehimlemeden önce multimetreyle kontrol et. Fiş yokken T ile TN kısa devre olmalı; fiş takılıyken fişin ucu T bacağıyla süreklilik göstermeli.

**Ö6. Tam güç: model ≈2,5 W temiz, ≈3,4 W %10 THD. Gerçek değer ölçülmeli.**
- TDA girişi doğrudan sürüldüğünde (ngspice, TDA2003_DS):
  - 2,45 W temiz (4,42 V tepe, THD %0,04).
  - %9,8 THD'de 3,45 W.
  - Çıkış salınımı −4,57 … +4,94 V (V12 = 11,6 V yükte).
- Tam zincirde (VOL = 1, GAIN = 0,5): 2,48 W ve THD %9,9. Micro-Cap'te 2,41 W ve %12,5.
- Micro-Cap'in "max ≈2,4 W" değeri LM386 ile TDA'nın aynı anda kırpmasından geliyor. TDA'nın kendi %10 THD gücü modelde ≈3,4 W.
- Modeldeki satürasyon düşümleri (VMP = VMN = 0,95 V + 120 mΩ) datasheet'in 14,4 V / 6 W noktasına uydurulmuş; 12 V'taki gerçek değer **doğrulanmadı**.

### NOT

- **N1. Netlist eşliği tam.** KiCad netlisti ile Micro-Cap şeması arasında değer ya da bağlantı farkı yok (1. bölüm). PCB pedlerinin ağları da netlistle birebir aynı: 0 fark (`pcbcheck.py`). Netlistte olmayan tek şey board-only R32 (GND–GND) ve R33 (TDA çıkış ağında, 0,8 mm tel); ikisi de amaçlandığı gibi.
- **N2. C22'nin (1 µF elko) yönü TDA2003 pin 1'in DC'sine bağlı.** + ucu pin 1'de (`netlist.net:6355`). Modelde pin 1 iç 150 k üzerinden 1,30 V'a oturuyor. Gerçek TDA2003'te pin 1'in DC değeri datasheet'ten doğrulanamadı. Kartta pin 1 ölçülmeli; negatif çıkarsa C22 ters çevrilmeli ya da bipolar konmalı. Ters gerilim en fazla birkaç yüz mV, risk düşük.
- **N3. C11 yönü Micro-Cap'te KiCad'e göre ters.** Seri R8–C11 sırası iki şemada farklı, ama LM386 pin 1 ve pin 8 ikisi de ≈1,19 V'ta. Etkisi yok. KiCad'deki yön (+ pin 1 tarafında) datasheet ile aynı.
- **N4. Micro-Cap kulaklığı 32 Ω tek kulak olarak modelliyor.** Kartta T ve R birleşik olduğu için stereo kulaklık 16 Ω görür. Kulaklık seviyesi Micro-Cap'in 6b tablosundan ≈1,9 dB düşük olur.
- **N5. Micro-Cap dosyasında eski notlar var.**
  - `amfi_tasarim.cir:2305/2684` "takılacak hal C15 330p" diyor; README'ye göre 220p + 33p takılıyor.
  - Rapor 01/02 "C9 yok" ile koşulmuş, `.DEFINE C9V 22u` (satır 2675) ise varsayılanı 22 µ yapıyor.
  - 03a ve 04'teki "C9 22 µF" satırları RV4 = 0'a, yani **DRIVE tam sağ** durumuna karşılık geliyor. DRIVE = 0,5'te (RV4 1,1 k) 100 mV girişte LM386 kırpmıyor: O386 3,0–8,3 V, THD %0,74 (ngspice B0.1).
- **N6. Modellerden kaynaklanan sayısal tuzaklar (devre hatası değil).**
  - (a) LM386EE + TDA2003_DS ile ngspice ikinci, sahte bir DC çözüm buluyor (GAIN = 0,1'de V2 = 3,1 V, "kilitlenmiş" hal). `.nodeset` ile giderildi.
  - (b) TDA2003_DS'nin çıkış DC'si R_SF·C_SF = 1 s zaman sabitiyle oturuyor. Bu yüzden açılış "pop"unu ve yükselme süresini bu model söyleyemez. Açılış simülasyonunda 60 ms'de TDA çıkışı yalnız 0,95 V'taydı.
  - (c) TDA2003 kararlılığı (üst −3 dB 106 kHz, 1 MHz'de 19,5 dB, faz −92°) Micro-Cap 6d ile aynı. Bu sonuç modelin kendi parametrelerinden (GBW = 10 MHz, PM = 45°) geliyor; gerçek çipin kararlılığını kanıtlamaz.
- **N7. Geri besleme ve Zobel değerleri datasheet uygulama devresiyle aynı.**
  - R25 220 Ω / R26 2,2 Ω (Gv = 40 dB), C23 470 µF.
  - Zobel C24 100 nF + R27 1 Ω, besleme C6 100 nF (TDA yanında) + C7 1000 µF.
  - Çıkış kondansatörü datasheet'te 1000 µF, kartta 2200 µF; 4 Ω için daha iyi (alt kesim 18 Hz).
  - Datasheet'in bazı kopyalarında bant sınırlama için Rx ≈ 39 Ω / Cx ≈ 39 nF (Rx = 20·R2, Cx = 1/(2πB·R1)) var; kartta yok. Bu ağın yerini ve gerekliliğini bu oturumda datasheet görüntüsünden doğrulayamadım. TDA girişinin önünde C21 ile ≈5,9 kHz alçak geçiren var.
- **N8. TR1 10 k, BF245B'nin bütün datasheet aralığını karşılıyor.** Drain ≈ 7 V için gereken TR1:

| Örnek | Idss | Vp | Gereken TR1 |
|---|---|---|---|
| Zayıf | 6 mA | −1,6 V | ≈2,2 k |
| Tipik model | 10 mA | −2,5 V | ≈3,4 k |
| Güçlü | 15 mA | −3,8 V | ≈5,5 k |

- **N9. SW1'in orta konumu.** Repo notuna göre gövdede "ON ON" yazıyor. Orta konum yoksa "Normal" ayarı olmaz (`parca-gorselleri/README.md`). Takmadan önce kontrol edilmeli.
- **N10. LM386 ve TDA2003 kat kazançları elle hesapla da tutuyor.**
  - LM386: 2·15k / (150 + 1,35k‖1,2k) = 38,2×.
  - TDA: 1 + 220/2,2 = 101×.
  - Giriş alçak geçireni: 1/(2π·(47k‖10k)·3,3n) = 5,85 kHz.
  - Giriş empedansı: R5 + R6 = 1,033 MΩ.

---

## 1. Netlist eşliği: KiCad (`netlist.net`) ↔ Micro-Cap (`amfi_tasarim.cir`)

**Yöntem**
- KiCad: `parse_net.py`, s-ifade ayrıştırıcı. Çıktı `kicad.json`.
- Micro-Cap: `mc_extract.py`, şemadaki bileşen ve tel geometrisinden düğüm çıkarma. Repodaki `araclar/verify_strict.py` mantığı genişletildi. Çıktı `mc.json`.
- Ağlar elle karşılaştırıldı. Micro-Cap düğüm adları: IN, GATE, SRC, DRAIN, GAININ, GAINW, O386, X, Y, USOUT, UKOUT, ISFW, Z, TIN, TNEG, TOUT, SPK, HPS.

### 1a. Birebir aynı (değer + iki uç)

| Grup | Parçalar |
|---|---|
| Besleme | D1 1N5822, C1 2200µ, C2 100n, C6 100n, C7 1000µ (V12); R1 100 (V12→V2); C3 220µ, C4 100n, C8 100µ (V2); R2 1k (V2→V3); C5 100µ (V3) |
| Giriş / JFET | R5 33k (jak T→G), R6 1M (G→GND), Q1 (D/G/S), R4 6k8 (V3→D), C9 22µ (+ S'de) → RV4 → GND, C10 100n (D→GAININ) |
| Gain / SW1 | RV1 (3 = GAININ, 2 = GAINW, 1 = GND), R7 15k (GAINW→GND), CB1 470p (GAININ↔SW1-B), CD1 3n3 (SW1-A→GND), SW1 ortak = GAINW |
| LM386 | pin 3 = GAINW, pin 2 = GND, pin 4 = GND, pin 6 = V2, pin 7 = C12 10µ, pin 1–R8 1k2–C11 10µ–pin 8, pin 5 = O386, R9 10 + C13 47n Zobel, C14 4µ7 (O386→X) |
| US yığını | R10 100k (X→GND), R11 100k, C16 100n, C17 47n, R14 150k, R15 120k, R16 6k8, R13 100k |
| UK yığını | R12 10k (X→Y), R17 4k7, C18 470p, R19 91k, R18 33k, C19 22n, C20 22n, R21 470k |
| ISF / VOL | RV2 (1 = US ucu, 3 = UK ucu, 2 = ISFW), RV3 (3 = ISFW, 1 = GND, 2 → R23 47k), R24 10k, C21 3n3, C22 1µ |
| TDA2003 | pin 1 = TIN, 2 = TNEG, 3 = GND, 4 = TOUT, 5 = V12; R25 220 (TNEG–TOUT), R26 2,2 + C23 470µ, R27 1 + C24 100n, C25 2200µ (TOUT→SPK) |
| Çıkış | R28 10 (SPK→HPS), R29 330 (HPS→GND), hoparlör SPK–GND (KiCad: J2.TN → TB2) |

### 1b. Eşdeğer ama farklı yazılmış (fark değil)

| KiCad | Micro-Cap | Not |
|---|---|---|
| R20 120k + R30 10k seri | R20 = 130k | aynı |
| R22 22k + R31 2,2k seri | R22 = 24,2k | aynı |
| C15 220p ‖ C26 33p | C15 = {C15V} = 253p | aynı |
| TR1 10k trimer (değişken direnç: 1 = S, 2 + 3 = GND) | RSRC = 3,45k sabit | drain ≈ 6,9 V ayarı |
| RV1–RV3 3 uçlu pot | RVxA / RVxB, uçlarda +10 Ω | yön eşleşmesi doğru (aşağıda) |
| RV4 (1 + 2 = GND, 3 = C9−) | 2,2k·(1−DRIVE) + 1 mΩ | saat yönü = direnç azalır (pin 3 CW ucu) |
| SW1 kablo (P1 B, P2 ortak, P3 A) | CB/CD = IF(SW, değer, 1 fF) | aynı |
| J2: T + R → SPK, S → HPS | RHP 32 Ω SPK–HPS (HP = 1) | stereo kulaklık 16 Ω görür (N4) |
| R5 33k (kartta 22k + 10k = 32k) | R5V = 33k | etkisi ≤ 0,01 dB (MC 2f) |
| C11, C22 kutup yönleri | Micro-Cap'te kutupsuz | N2, N3 |

### 1c. Kartta olup simülasyonda olmayan (normal)
- F1 sigorta, güç anahtarı (P4/P5), TB1 / TB2 klemensleri, D2 LED + R3 2,2k (Micro-Cap notu "~4 mA, simüle edilmedi").
- J1'in kesici kontağı (TN → GND).
- J2'nin kesici kontakları (TN → hoparlör, RN boş).
- MH1–MH5, board-only R32 ve R33 tel köprüleri.
- ngspice netlistine LED ile sigortayı (0,1 Ω) ekledim. LED'li toplam akım 45,7 mA; Micro-Cap'te LED'siz 41,2 mA.

### 1d. Pin / footprint kontrolü

| Parça | Netlist (pin → ağ) | Datasheet / ürün çizimi | Sonuç |
|---|---|---|---|
| U1 LM386 DIP-8 | 1 GAIN, 2 −IN = GND, 3 +IN, 4 GND, 5 OUT, 6 V+ = V2, 7 BYPASS, 8 GAIN | standart LM386 pinout | ✓ |
| U2 TDA2003 TO-220-5 (Pentawatt) | 1 +IN, 2 −IN, 3 GND, 4 OUT, 5 V12; pedler 1,7 mm adım, tek pinler bir sırada, çiftler 3,7 mm önde | 1 +in, 2 −in, 3 GND, 4 out, 5 Vs | ✓ (pin sırası). Gövde yönü montajda kontrol edilmeli |
| Q1 BF245B TO-92 | 1 G, 2 S, 3 D | NXP: 1 D, 2 S, 3 G | **K1** |
| RV1–RV4 WH148 | pedler 1 (−5), 2 (0), 3 (+5), "ön kenar" +y'de | önden bakınca 1 sol, 2 orta, 3 sağ; CW → 3 | ✓ GAIN/VOL CW = artar, ISF CW = UK, DRIVE CW = R azalır (README ile tutarlı) |
| TR1 3296W | 1 = S, 2 (silgi) = 3 = GND | değişken direnç | ✓ |
| J2 PJ-324M | S (0;−1,7), TN (4,1;−5,9), T (4,6;−13), R (−2,6;−8,6), RN (−5,2;−9,6) | çizim: pin 1 @1,7 (sleeve), 5 @5,9 (sol normal), 4 @13 (sol kontak), 3 @8,6 (sağ kontak), 2 @9,6 (sağ normal); yanal 2,6 / 5,2 / 4,1 / 4,6 | ✓ geometri ve görevler birebir: S = 1, TN = 5, T = 4, R = 3, RN = 2 |
| J1 6,35 mm mono | S (ön, kaçık), TN (orta), T (arka) | çizim yalnız delik yerlerini veriyor; mono sürümde orta/arka görevi yok | S ✓; T/TN **doğrulanmadı** (Ö5) |
| D1 1N5822 DO-201AD | 1 = K (V12), 2 = A | bant = katot | ✓ |
| D2 LED | 1 = K (GND), 2 = A (R3) | — | ✓ |
| Elkolar | C1, C3, C5, C7, C8 + V hatlarında; C9 + S'de (1,93 V); C14 + O386'da (5,65 V); C23 + R26 tarafında (5,6 V); C25 + TDA çıkışında (5,6 V); C12 + pin 7'de | DC'ler ngspice OP'den | ✓ (C22 için N2) |
| SW1 | P1 = B (Bright), P2 = ortak, P3 = A (Dark) | kol yukarı → ortak–alt (B) | README ile tutarlı ✓ |
| Güç anahtarı | P4 = orta (sigortadan sonra), P5 = alt (1N5822) | kol yukarı → orta–alt kapalı | README ile tutarlı ✓ |

---

## 2. ngspice: KiCad netlistinden bağımsız simülasyon

### 2a. Dosyalar ve model değişiklikleri
- `gen.py`: `kicad.json` → ngspice netlisti. Micro-Cap dosyasına bakmaz. Örnek çıktı: `amfi_kicad_ngspice.cir`.
- `models.lib`: `amp_models_v4.lib`'den alındı. Değişiklikler:
  1. `LIMIT(x,a,b)` → `min(max(x,a),b)` (ngspice'ta LIMIT yok).
  2. `ngbehavior=psa` ile PSpice tarzı `E/G VALUE=` ve `PARAMS:` kabul ediliyor.
  3. Micro-Cap'in yerleşik 1N5822 modeli yerine yaklaşık bir Schottky modeli eklendi (IS 40 µ, RS 25 mΩ, N 1,25). Yaklaşık bir sarı LED modeli eklendi.
  4. BF245B için datasheet uç örnekleri eklendi (BF245B_LO / BF245B_HI).
- Yardımcı betikler:
  - `run.py`: ngspice çağrısı.
  - `ac.py`: AC koşuları.
  - `tr.py`, `psweep.py`, `psweep2.py`: transient, FFT/THD ve TDA kayıp gücü.
  - `pcbcheck.py`: PCB pedi ↔ netlist karşılaştırması.
- Çıktılar `runs/` altında.

### 2b. DC çalışma noktası (GAIN = ISF = VOL = 0,5; TR1 3,45k)

| Büyüklük | ngspice | Micro-Cap (01) |
|---|---|---|
| V12 | 11,77 V | 11,78 V |
| V2 / V3 | 11,24 / 10,68 V | 11,26 / 10,70 V |
| Q1 D / S / G | 6,88 / 1,93 / ≈0 V | 6,89 / 1,93 / ≈0 |
| JFET Id, Vds | 0,559 mA, 4,95 V | 0,56 mA, 4,96 V |
| LM386 çıkışı | 5,654 V | 5,662 V |
| TDA pin 1 / çıkış | 1,30 / 5,636 V | 1,30 / 5,643 V |
| TDA boşta akımı | 35,95 mA (Pd 0,42 W) | 36,0 mA |
| R1 / R2 / R3 akımı | 5,23 mA / 0,56 mA / 4,48 mA (LED) | 5,23 / 0,56 / — |
| Toplam besleme akımı | 45,7 mA (LED dahil) | 41,2 mA (LED yok) |

### 2c. AC (giriş 1 V = 0 dB; C9 yok, Micro-Cap 02 ile aynı ayar)

| Düğüm | 100 Hz / 1 kHz / 5 kHz, ngspice | Micro-Cap 2b |
|---|---|---|
| DRAIN | 3,4 / 3,4 / 3,4 | 3,4 / 3,4 / 3,4 |
| GAINW | −12,9 / −12,7 / −12,7 | aynı |
| O386 | 18,9 / 19,2 / 19,2 | aynı |
| ISFW | 3,4 / 1,3 / 8,3 | 3,4 / 1,4 / 8,3 |
| TIN | −28,4 / −30,6 / −26,1 | −28,4 / −30,5 / −26,1 |
| SPK | 6,2 / 9,3 / 13,9 | 6,2 / 9,4 / 13,9 |

- Tepe 14,2 dB @ 3,68 kHz, −3 dB bandı 1,41–9,24 kHz. Micro-Cap: 14,2 dB @ 3,6 kHz, 1,36–9,6 kHz.

**SW1 konumları**

| Konum | Tepe | −3 dB bandı | Micro-Cap |
|---|---|---|---|
| Dark | 13,0 dB @ 2,92 kHz | 1,21–6,06 kHz | 13,1 @ 2,8 kHz |
| Normal | 14,2 dB @ 3,68 kHz | — | 14,2 @ 3,6 kHz |
| Bright | 15,7 dB @ 6,30 kHz | — | 15,7 @ 6,2 kHz |

- Bright, GAINW'da 20 kHz'de +8,0 dB yükseltiyor. Micro-Cap: +8 dB.

**ISF (ton katı çukuru)**

| ISF | Çukur | 5 kHz transfer | Micro-Cap |
|---|---|---|---|
| 0 (US) | 397 Hz / −22,1 dB | −8,0 dB | 394 Hz / −22,1 / −8,0 |
| 0,5 | 413 Hz / −21,4 dB | −10,8 dB | 414 Hz / −21,5 / −10,8 |
| 1 (UK) | 446 Hz / −19,8 dB | −12,4 dB | 425 Hz / −19,8 / −12,4 |

- UK'de çukur frekansı 21 Hz farklı çıktı. Çukur düz olduğu için bu frekans çözünürlüğünden kaynaklanıyor.

**GAIN (SPK @1 kHz)**

| GAIN | ngspice | Micro-Cap |
|---|---|---|
| 0,1 | 0,6 dB | 0,7 dB |
| 0,55 | 10,1 dB | 10,2 dB |
| 1 | 21,8 dB | 21,9 dB |

- VOL = 1'de SPK 17,6 dB; Micro-Cap 17,7 dB.

**C9 22 µ + DRIVE (JFET kazancı @1 kHz)**

| DRIVE | ngspice | README |
|---|---|---|
| 0 | ×3,12 | ×3,1 |
| 0,5 | ×4,27 | — |
| 1 | ×10,83 | ×10,8 |

### 2d. Transient: kırpılma ve 4 Ω güç (1 kHz)

**Zincir: VOL = 1, GAIN = 0,5, C9 yok (Micro-Cap 3b ile aynı)**

| VIN tepe | SPK tepe | P (temel) | THD | Micro-Cap |
|---|---|---|---|---|
| 0,02 | 0,15 | 3 mW | %0,03 | 3 mW, %0,0 |
| 0,22 | 1,68 | 0,35 W | %0,19 (H2) | 0,35 W, %0,2 |
| 0,42 | 3,2 | 1,28 W | %0,37 | 1,29 W, %0,4 |
| 0,52 | 3,96 | 1,96 W | %0,46 | — |
| 0,62 | −4,54 / +4,70 | 2,48 W | %9,9 (H3 %8,1) | 2,41 W, %12,5 |
| 0,82 | −4,56 / +4,94 | 1,83 W | %38,5 | 2,21 W, %32 |
| 1,02 | −4,57 / +4,95 | 1,77 W | %44,8 | 2,11 W, %40 |

- İlk kırpan LM386 (0,53…10,4 V). Micro-Cap'le aynı.
- Kırpılmanın derin bölgesinde güç / THD rakamları Micro-Cap'ten %10–20 farklı. Bunun nedeni FFT penceresi ve çözücü toleransı; o bölgede tek bir sayı anlamlı değil.

**Yapım hali: C9 + DRIVE 0,5, GAIN = VOL = 0,5**

| VIN tepe | Sonuç |
|---|---|
| 50 mV | THD %0,37 |
| 100 mV | THD %0,74, LM386 kırpmıyor |
| 300 mV | LM386 kırpıyor, THD %37, 0,34 W |
| 1 V | THD %65, 0,49 W |

**TDA tek başına:** bkz. Ö6.

### 2e. TDA2003 kayıp gücü
bkz. Ö4. Model: boşta 0,42 W, en fazla 2,17 W. Hesap: 2,15 W.

### 2f. Kararlılık
bkz. N6c ve N7. Kapalı çevrim 39,9 dB; üst −3 dB 106 kHz; tepe yok (en fazla 39,94 dB @ 4 kHz).

---

## 3. Micro-Cap raporlarıyla karşılaştırma: özet

| Konu | Uyum | Farkın nedeni |
|---|---|---|
| DC (01) | ≤ 20 mV | 1N5822 modeli farklı; ngspice'ta LED var |
| AC kazanç ve şekil (02a–g) | ≤ 0,1 dB | — |
| ISF UK çukur frekansı | 446 / 425 Hz | düz çukur, nokta çözünürlüğü |
| Temiz güç / max güç (03b) | 1,28 / 2,48 W ↔ 1,29 / 2,41 W | — |
| Derin kırpılmada güç / THD | %10–20 | FFT penceresi, çözücü; anlamlı değil |
| TDA kararlılığı (06d) | aynı | aynı model |
| TDA alt kesimi (06d) | 158 ↔ 151 Hz | nokta çözünürlüğü; hesap 154 Hz |
| "max ≈2,4 W" yorumu | TDA tek başına %10 THD'de ≈3,4 W veriyor (model) | Micro-Cap'in sınırı LM386 + TDA'nın birlikte kırpması |
| C9 satırları (03a, 04) | DRIVE tam sağ durumu | rapor DRIVE eklenmeden önce yazılmış (N5) |
| Tasarım hatası olarak | yok | Ö1–Ö3 tasarım seçimi / parça seçimi |

Model kaynaklı ve doğrulanamayanlar:
- TDA2003'ün 12 V'taki gerçek salınımı ve gücü.
- Pin 1'in DC değeri (C22 yönü).
- Gerçek kararlılık.
- Açılış popu.
- BF245B'nin gerçek Idss / Vp değerleri (TR1 aralığı bunu karşılıyor).
- Gürültü / SNR: ngspice'ta tekrar koşulmadı. Micro-Cap'in 80–83 dB değeri TDA2003_DS'ye elle eklenmiş 2,7 k gürültü direncine dayanıyor; **doğrulanmadı**.

---

## 4. Parça değerleri, gerilim ve güç sınırları

| Parça | Çalışma (ngspice / hesap) | Sınır | Sonuç |
|---|---|---|---|
| Elkolar (hepsi 25 V, README) | en yüksek düğüm V12 ≈ 11,8 V; adaptör boşta ~12,5 V varsayımı | 25 V | ✓ yeterli pay |
| Film / seramik kondansatörler | ≤ 12 V | BOM'da gerilim yok | doğrulanmadı (pratikte sorun beklenmez) |
| R26 2,2 Ω | i ≈ Vout/222 → 4,5 V tepede 20 mA tepe → < 1 mW | 0,25 W | ✓ |
| R25 220 Ω | ≈14 mA rms → ≈45 mW (tam güç) | 0,25 W | ✓ |
| R27 1 Ω (Zobel) | 1 kHz'de ihmal edilebilir; 20 kHz tam güçte ≈2 mW | 0,25 W | ✓ (yalnız salınımda ısınır) |
| R28 10 Ω | hoparlör modunda ≈1 mW; kulaklık modunda ihmal edilebilir; **sleeve topraklanırsa ≈1,1 W** | 0,25 W | Ö1 |
| R29 330 Ω | 3,3 V rms çıkışta ≈33 mW | 0,25 W | ✓ |
| R33 (0,8 mm tel, TDA çıkış ağı) | tepe ≈1,2 A | tel | ✓ |
| R3 2,2k (LED) | 4,48 mA, ≈44 mW | 0,25 W | ✓; LED akımı uygun |
| R1 100 Ω (LM386 RC) | 5,2 mA DC, ≈2,7 mW; V2 düşümü 0,52 V | — | ✓ |
| R2 1k (JFET RC) | 0,56 mA, ≈0,3 mW | — | ✓ |
| Adaptör 12 V / 2 A | ortalama akım: temiz tam güçte 0,37–0,49 A, sert kırpmada en fazla 0,59 A (7 W) | 2 A | ✓ |
| F1 1 A | sürekli ≤ 0,59 A ortalama | açılış I²t 0,34–1,1 A²s | Ö3 (T1A) |
| 1N5822 | ≈0,4–0,6 A'de Vf ≈ 0,4 V → ≈0,2 W; açılışta 18–58 A tepe (ideal kaynakla) | 3 A sürekli, 80 A darbe (datasheet tipik) | ✓ |
| TDA2003 Pd | 2,15–2,17 W en kötü | Tj 150 °C, Rth j-c 3 °C/W | Ö4 |

---

## 5. Doğrulanmayanlar (açıkça)
- BF245B'nin Fairchild/onsemi pin numaralandırması.
- J1 mono jakın T / TN bacakları.
- SW1'in gerçekten ON-OFF-ON olup olmadığı.
- Gerçek TDA2003'ün pin 1 DC'si, 12 V'taki gücü ve kararlılığı.
- Datasheet'teki Rx/Cx ağının yeri.
- Klips soğutucunun Rth değeri.
- Hızlı 1 A sigortanın I²t değeri.
- Gürültü / SNR.
- Kondansatörlerin (film / seramik) gerilim değerleri.

Kaynaklar (pinout / datasheet):
- BF245 (NXP pinning 1 d, 2 s, 3 g): https://www.rlocman.ru/datasheet/data.html?di=164103 · https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Fet/BF245A-B-C_2.pdf
- TDA2003 (Rth j-c 3 °C/W; uygulama devresi Rx/Cx formülü): https://www.alldatasheet.com/html-pdf/25035/STMICROELECTRONICS/TDA2003/3247/2/TDA2003.html · https://circuitbasics.com/Staging/wp-content/uploads/2016/10/Contek-TDA2003-Datasheet.pdf
- PJ-324M ve 6,35 mm jak: repodaki `parca-gorselleri/03_…`, `04_…`, `01_…`, `02_…`
