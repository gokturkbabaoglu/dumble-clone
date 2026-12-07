# 12 V gitar amfisi — BF245B JFET + LM386 + TDA2003, ISF ton kontrolü

12 V ile çalışan, 4 Ω 6,5" full range hoparlör süren küçük bir pratik amfisi. Drive, Gain, ISF (US ↔ UK karakter), Volume kontrolleri, Dark/Normal/Bright anahtarı ve kesicili 3,5 mm kulaklık çıkışı var. Tek yüzlü, ev yapımı baskı devre; pot, jak ve LED kartın ön kenarına lehimli.

> Bu repo yalnızca bu 12 V JFET/op-amp amfisi içindir. Lambalı 5F1 amfi projesi ayrıdır.

## Durum (4 Aralık 2026)

- **Son durum (8 Aralık 2026):** [`kart-tasarimlari/DURUM_2026-12-08_URETIM_ONCESI.md`](kart-tasarimlari/DURUM_2026-12-08_URETIM_ONCESI.md) (üretim adayı E11, kenar kararı, R28, montaj kontrolleri, lazer dosyaları). Depo haritası: [`depo-haritasi/`](depo-haritasi/README.md).
- **Kart elle çizildi ve bağımsız incelemelerden geçti.** En güncel üç kart flaşta; üçü de DRC 0 ihlal / 0 bağlantısız. Üçünde de kullanıcının elle taşıdığı vida delikleri ve alt bakırda bir easter egg var: kırık saplı Les Paul silueti ve GND'ye oyulmuş "hope this outlives / ur guitar" yazısı ([`bakir-gorseli/`](bakir-gorseli/)).
  - **E11 = v2.5.5 (üretim adayı):** [`guncel/1_v2.5.5_E11_E9-vida-delikleri-easter-egg/`](guncel/1_v2.5.5_E11_E9-vida-delikleri-easter-egg/). Tabanı E9 = v2.5.2: E7 + C6 (100 nF) TDA2003'ün yanında. İki bağımsız kör incelemede de önerilen kart (86 puan; E8 81, E7 79).
  - **E12 = v2.6.1:** [`guncel/2_v2.6.1_E12_E8-vida-delikleri-easter-egg/`](guncel/2_v2.6.1_E12_E8-vida-delikleri-easter-egg/). Tabanı E8 = v2.6.0 ortak model: C6 TDA2003'ün yanında, 3 kısa düz GND teli (W1–W3), kenar kuralı düzeltmesi.
  - **E10 = v2.5.4:** [`guncel/3_v2.5.4_E10_E7-vida-delikleri-easter-egg/`](guncel/3_v2.5.4_E10_E7-vida-delikleri-easter-egg/). Tabanı E7 = v2.5.0, kullanıcının son el çizimi: 178 × 98 mm, tek yüz, yalnız 2 atlama (R32, R33).
- **Üretim:** Creality Falcon 2 40 W diyot lazer: bakıra mat siyah boya → lazerle bakır olmayacak yerlerin boyası kazınır (alt bakır negatif + aynalı) → perklorür / sodyum persülfat → delme → dış hat testereyle (FR4 lazerle kesilmez).
- **Basmadan önce yapılacaklar** ([`kart-tasarimlari/YAPILACAKLAR.md`](kart-tasarimlari/YAPILACAKLAR.md) "EN GÜNCEL"): E11 / E12 / E10 kararı; pot sırası altındaki iki iz kenara 0,2 mm, en az 1 mm içeri alınacak; R33 yerine 0,8 mm tel; E8'in W1–W3 telleri yalnız Eco1 katmanında çizili, montaj çıktısı gerek.
- Parçalar alındı. Kart henüz basılmadı, devre henüz denenmedi.
- Devre (netlist) Rev 5 + RV4 DRIVE; simülasyonlar [`simulasyonlar-microcap/`](simulasyonlar-microcap/README.md). Şema ve parça listesi hiçbir kart sürümünde değişmedi (elle çizilen kartta yalnız JP1 kaldırıldı: J1.TN doğrudan GND).

## Kart sürümleri

Bütün sürümler numaralı ve her klasörde `SURUM_NOTU.txt` var. Tam liste ve puanlar: [`kart-tasarimlari/00_HANGISI_NE.md`](kart-tasarimlari/00_HANGISI_NE.md), dönüm noktaları: [`kart-tasarimlari/DONUM_NOKTALARI.md`](kart-tasarimlari/DONUM_NOKTALARI.md).

| Sürüm | Ne | Nerede |
|---|---|---|
| **v2.x** | **Elle çizilen kart** (30.11–04.12): E1 = v2.0.0 boş kart … E7 = v2.5.0, E8 = v2.6.0, E9 = v2.5.2, **E10 = v2.5.4**, **E11 = v2.5.5**, **E12 = v2.6.1** (easter egg'li) | [`guncel/`](guncel/OKU_BENI.txt) (en güncel kopyalar), [`kart-tasarimlari/yedekler/`](kart-tasarimlari/yedekler/) (bütün dönüm noktaları) |
| v1.x | Claude'un otomatik kartları (27.11–01.12): v1.1.0 … v1.15.0. Otomatiklerin en temizi v1.12.1 (v12-final, 185 × 116,5, 17 tel) | [`eski/`](eski/README.md) |
| v0.5.0 | **Ana şematik kaynağı** + eski kart v5 (185 × 96, ince yollar). Bütün kartlar bu şematikten üretildi | [`kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/`](kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/) |
| v0.1–v0.4 | Eski dönem kartları (v1, v2/v3, ilk KiCad kartı v4) | [`eski/`](eski/README.md) |

Bağımsız puanlamalar (03.12): [`kart-tasarimlari/degerlendirme/`](kart-tasarimlari/degerlendirme/). Kriterli puanlamada E8 73,9 · v12-final 67,2 · E7 65,5; kör puanlamada (kart adları gizli, Falcon 2 lazer üretimi) E8 82,4 · E7 79,8 · v7 69,1 · … · v12-final 61,8.

## Klasörler

| Klasör | İçerik |
|---|---|
| [`guncel/`](guncel/OKU_BENI.txt) | **En güncel kartlar ve güçlü adaylar (kopya):** 1 E11, 2 E12, 3 E10, 4 v12-final, 5 v7, 6 v14 |
| [`bakir-gorseli/`](bakir-gorseli/) | Alt bakırdaki easter egg'in görselleri (kırık saplı Les Paul) |
| [`kart-tasarimlari/`](kart-tasarimlari/00_HANGISI_NE.md) | Süren çalışma: elle kartın dönüm noktaları (`yedekler/`), ana şematik (v0.5.0), notlar (`00_HANGISI_NE.md`, `DONUM_NOKTALARI.md`, `DURUM.md`, `YAPILACAKLAR.md`), araçlar (`araclar/`), puanlamalar (`degerlendirme/`). Ham deneyler (`deney/`) yalnız yerelde |
| [`eski/`](eski/README.md) | Eski kart sürümleri, sürüm adıyla: v0.1–v0.4 eski dönem, v1.1.0–v1.15.0 otomatik kartlar, deneme özetleri |
| [`simulasyonlar-microcap/`](simulasyonlar-microcap/README.md) | Micro-Cap 12 simülasyonları: DC, AC, transient, THD, gürültü, empedans/kararlılık, C9/RV4, diğer amfilerle karşılaştırma |
| [`parca-gorselleri/`](parca-gorselleri/README.md) | Jak, anahtar ve soğutucu ürün görselleri/ölçü çizimleri |

Eski çalışma dalları GitHub'da `eski/` önekiyle, sürüm adıyla duruyor (ör. `eski/v0.3.0_kart-v3`); içerikleri `main` geçmişinde de var.

## Kontroller

| Kontrol | Parça | Ne yapar |
|---|---|---|
| Drive | RV4 B2.2K lineer + C9 22µ | JFET katının kazancı: ilk %70 temiz–sıcak, son %30 crunch–overdrive |
| Gain | B100K + R7 15k | LM386 katına giren sinyal; düşükte temiz, yüksekte crunch |
| SW1 | Mavi ON-OFF-ON | Yukarı Bright (470p) / orta Normal / aşağı Dark (3,3n) |
| ISF | B250K | Bir uç US (Fender tipi), öbür uç UK (Marshall tipi) |
| Volume | B500K | Güç katına giden seviye |
| Kulaklık | PJ-324M (kesicili) | Fiş takılınca hoparlör susar; L-pad (10 Ω / 330 Ω) |
| Güç | Kırmızı ON-ON, 6 bacak | Yukarı = açık |

- **Sinyal yolu:** gitar → Q1 BF245B → Gain + Dark/Bright → LM386 (≈38×) → ISF (iki sabit ton yığını arasında geçiş) → Volume → 47k/10k bölücü + ≈6 kHz alçak geçiren → TDA2003 (≈40 dB) → hoparlör / kulaklık
- **Besleme:** 12 V / 2 A adaptör → panel DC jak → TB1 → 1 A sigorta → güç anahtarı → 1N5822 → V12; RC filtrelerle LM386 (100 Ω) ve JFET (1k) beslemeleri ayrılır

## Kablolama

Kabloyla bağlanan parçalar: SW1 (Dark/Normal/Bright), güç anahtarı, panel DC jak ve hoparlör.

- **SW1** → P1 (B), P2 (orta), P3 (A). Bacaklar dikey takılır: üst = A (Dark), orta = ortak, alt = B (Bright). Kol yukarı = Bright.
- **Güç anahtarı** → P4 / P5: tek sütunun orta ve alt bacakları kullanılır (orta = sigortadan sonra, alt = 1N5822'ye). Kol yukarı = açık.
- **DC jak** → TB1, **hoparlör** → TB2 (kulaklık jakının kesici kontağından gelir). Hoparlör kabloları hoparlörde lehimlenir, kablolar burgulanır.

## Parça listesi (takılacak haliyle)

★ = tasarımdan farklı; çalışmayı bozmadığı için böyle bırakıldı (notlar aşağıda).

**Dirençler**

| Değer | Adet | Referanslar |
|---|---|---|
| 1 Ω | 1 | R27 |
| 2,2 Ω | 1 | R26 |
| 10 Ω | 2 | R9, R28 |
| 100 Ω | 1 | R1 |
| 220 Ω | 1 | R25 |
| 330 Ω | 1 | R29 |
| 1k | 1 | R2 |
| 1,2k | 1 | R8 |
| 2,2k | 2 | R3, R31 |
| 4,7k | 1 | R17 |
| 6,8k | 2 | R4, R16 |
| 10k | 4 | R12, R24, R30, R5b ★ |
| 15k | 1 | R7 |
| 22k | 2 | R22, R5a ★ |
| 33k | 1 | R18 |
| 47k | 1 | R23 |
| 91k | 1 | R19 |
| 100k | 3 | R10, R11, R13 |
| 120k | 2 | R15, R20 |
| 150k | 1 | R14 |
| 470k | 1 | R21 |
| 1M | 1 | R6 |

**Kondansatörler** (elektrolitiklerin hepsi yeni alındı, 25 V)

| Değer | Tür | Adet | Referanslar |
|---|---|---|---|
| 220p (221) | seramik | 1 | C15 |
| 33p | seramik | 1 | C26 |
| 470p | seramik | 2 | CB1, C18 |
| 3,3n | film | 2 | CD1, C21 |
| 22n | film | 2 | C19, C20 |
| 47n | film | 2 | C13, C17 |
| 100n | film | 6 | C2, C4, C6, C10, C16, C24 |
| 1µ | elektrolitik | 1 | C22 ★ |
| 4,7µ | elektrolitik | 1 | C14 |
| 10µ | elektrolitik | 2 | C11, C12 |
| 22µ | elektrolitik | 1 | C9 ★ (RV4 ile seri) |
| 100µ | elektrolitik | 2 | C5, C8 |
| 220µ | elektrolitik | 1 | C3 |
| 470µ | elektrolitik | 1 | C23 |
| 1000µ | elektrolitik | 1 | C7 |
| 2200µ | elektrolitik | 2 | C1, C25 |

**Diğer**

| Parça | Adet | Referans |
|---|---|---|
| BF245B | 1 | Q1 |
| LM386 + DIP-8 soket | 1 | U1 |
| TDA2003 + klips soğutucu | 1 | U2 (soğutucu kartın arka kenarından taşar) |
| 1N5822 | 1 | D1 |
| Sarı LED (+ R3 2,2k) | 1 | D2 |
| 10k trimer | 1 | TR1 (drain ≈7 V'a ayarlanır) |
| B100K / B250K / B500K pot, 16 mm (WH148 tipi) | 1/1/1 | RV1 / RV2 / RV3 |
| B2.2K pot (lineer) | 1 | RV4 ★ DRIVE (C9 ile seri) |
| 6,35 mm mono jak | 1 | J1 |
| PJ-324M | 1 | J2 |
| Vidalı klemens, 2'li | 2 | TB1, TB2 |
| Sigorta yuvası + 1 A sigorta | 1 | F1 ★ |
| Mavi ON-OFF-ON anahtar | 1 | SW1 |
| Kırmızı ON-ON 6 bacaklı anahtar | 1 | Güç |
| Panel DC jak, 3 uçlu | 1 | — |
| Bakır plaket 20 × 20 cm | 1 | — |
| M3 vida / mesafe | 5 | MH1–MH5 |
| Tel köprü (0,6 mm bakır tel) | 1 | JP1 — 5,08 mm (giriş susturma köprüsü; elle çizilen E7/E8 kartında yok, onun yerine R32 0 Ω / R33 0,8 mm tel köprü, E8'de ayrıca W1–W3 GND telleri) |
| 4 Ω 6,5" full range kâğıt hoparlör | 1 | Kablolar hoparlörün üzerinde lehimlenir, karta TB2 ile bağlanır |
| 12 V / 2 A adaptör | 1 | — |
| Kutu ve pot düğmeleri | — | 3D baskı |

**Düzenleme notları**

- **R5 33k → 22k + 10k seri ★**: ters U şeklinde R5 deliklerine. Tek 33k R18'e gider.
- **R20 + R30 = 120k + 10k, R22 + R31 = 22k + 2,2k**: kartta ayrı parçalar.
- **C22 ★ = 1 µF elektrolitik**: + ucu TDA2003 tarafına (TIN); kartta Ø5 mm / 2,0 mm elektrolitik yeri.
- **C9 + RV4 DRIVE ★**: C9 22 µF artık takılıyor ve RV4 ile seri bağlanıyor (bu seri kol TR1'e paralel): SRC → C9 (+ ucu SRC'de) → RV4 B2.2K (değişken direnç; uç + slider birleşik) → GND. RV4 yalnızca AC kazancı ayarlar, TR1 ile kurulan DC çalışma noktası (drain ≈ 7 V) değişmez. Simülasyon: JFET kazancı ×3.1 (tam sol, normal çalmada temiz) → ×10.8 (tam sağ, overdrive); düğmenin ilk %70'i temiz–sıcak, son %30'u crunch–overdrive. B2.2K pot alındı. Saat yönünde direnç azalacak şekilde bağlanır. Kartta ön kenarda, J1 ile Gain arasında.
- **Potlar B ★**: A pot alınmadı; Gain için R7 15k (slider–GND) takılır.
- **Sigorta ★ 1 A normal (hızlı)**: tasarımda yavaş atan öngörülmüştü. Açılışta C1/C7 ani akım çektiği için iki bağımsız inceleme de 1 A gecikmeli (T) öneriyor.
- **Elektrolitikler**: hepsi yeni, 25 V (en az 16 V gerekli; görünüm aynı olsun diye hepsi yenilendi).

**Montaj ve kart yapımı malzemeleri**

- TR1: 10k çok turlu trimer, 3296W tipi.
- Elektrolitikler 105 °C, aynı seri; C1, C7, C25 için mümkünse low ESR.
- TDA2003 için termal macun, M3 vida/somun; kartı kutuya sabitlemek için M3 aralayıcılar.
- Hoparlör kablosu 0,5–0,75 mm² ikili (≈50 cm); DC jak kablosu 0,5 mm² kırmızı/siyah (≈30 cm, burgulanacak); köprü teli izoleli tek damar (≈1 m); makaron; kablo bağı.
- Kart yapımı: Creality Falcon 2 40 W lazer + mat siyah sprey boya (kazıma maskesi), perklorür ya da sodyum persülfat, aseton/tiner, matkap uçları 0,8 / 1,0 / 1,3 mm ve montaj delikleri için 3,2 mm. Önce "50 mm – kumpasla ölç" ölçeğiyle lazerin ölçek testi.

## Eski rapor ve bağlantılar

- Eski devir raporları (v2/v3 ve v4 dönemi) ve eski kartın teslim raporu: [`eski/README.md`](eski/README.md).
- Çalışma günlüğü (kurallar, araçlar, her sürümün sorunları ve çözümleri): [`kart-tasarimlari/DURUM.md`](kart-tasarimlari/DURUM.md).
