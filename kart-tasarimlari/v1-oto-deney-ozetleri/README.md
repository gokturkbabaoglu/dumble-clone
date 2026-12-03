# v1 otomatik deneme özetleri (eski adı: deney-arsivi)

Ham deneme klasörü `deney/v1-oto-akis-denemeleri_2026-11-27_12-01/` yaklaşık 1,7 GB ve git dışında tutuluyor (yalnız yerelde). Bu klasörde GitHub'da saklamaya değer kısmı var.

## 185 × 96'nın en iyi iki denemesi (03.12'de `kart-tasarimlari/v1.7.1_…` ve `v1.7.2_…` olarak taşındı)
185 × 96 mm kartta, kurallara uyan (bakır ≥1,5 mm, boşluk ≥0,8 mm, tel tek düz parça ≤25 mm) en iyi iki deneme. İkisi de **tam bağlı değil**, yani baskıya hazır değil.

| Deneme | DRC ihlali | Bağlantısız uç | Tel | Kalan sorun |
|---|---|---|---|---|
| v1.7.1 (k16_r4) | 0 | 1 | 15 | R19–R20: tel ancak R20 gövdesinin üstünden geçerek kurulabiliyor |
| v1.7.2 (k16_r7) | 0 | 2 | 13 | RV2.2–RV3.3 (23 mm, arada pot gövdeleri) ve bir GND adası |

Her klasörde KiCad projesi (`amfi_yeni.kicad_pro` / `.kicad_pcb` / `.kicad_sch`), ayak izi kütüphanesi, DRC raporu (`drc.json`), yerleşim (`yer.json`), `istatistik.json` ve Freerouting girdileri (`route/`) var.

## `ozetler/`
Bütün deneme turlarının özet tabloları (`ozet.tsv`). Biçim tura göre değişir:
- `gece`: deneme adı + JSON (ayarlar, `baglantisiz`, `ihlal`, `tel_mm`, `via` …).
- `k8*`–`k16`: etiketli sütunlar (`bag`, `telihlal`, `drc`, `tel`, `via`).
- `k17`: deneme, DRC ihlali, bağlantısız uç, şema eşleşme hatası, tel denetimi notu.
- `gece`: v4 öncesi toplu yerleşim denemeleri (~90 deneme).
- `k8*`–`k14`: yeni kurallarla 185 × 96 ve 185 × 116 denemeleri; v8 buradan çıktı (k8v/k11).
- `k15`, `k16`: 185 × 96 için 16 ve 24 tohumluk turlar.
- `k17`: `araclar/acik.py` ile k15/k16'nın açık uçlarını kapatma turu. Bellek darlığı yüzünden yarıda kaldı (13 denemeden 9'u bitti).

## `guc_tohum.json`
v6'nın güç katı yerleşimi için elle hazırlanan başlangıç konumları.
