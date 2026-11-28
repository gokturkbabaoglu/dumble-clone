# Kart v9 — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-28 · Durum: **HOLD** (baskı denenmedi)

v8 + v8 inceleme düzeltmeleri: güç katı GND telleri (T12/T14) GÜÇ TELİ (Ø3,2/1,3 mm delik, ≥0,5 mm² kablo) ve her birine paralel ikinci tel; J2 boşluk istisnası yalnız R–RN; README/secim.json tutarlılığı

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 116.0 mm |
| En ince alt iz | 1.5 mm |
| İz genişliği dağılımı (uzunluk) | 1.5 mm: %4.5, 1.8 mm: %1.7, 2.0 mm: %78.0, 2.5 mm: %13.1, 3.0 mm: %2.7 |
| ≥ 2 mm iz oranı | %93.8 |
| Atlama teli | 16 tel (16 düz parça, toplam 145 mm), 32 tel deliği (Ø2,6 mm ped / 0,9 mm delik) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 207 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |
| Freerouting | seçilen üst yüz maliyeti 30 (2 deneme) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm (genişletmede önce ≥ 1,0 mm denendi), kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- İzler 1,5 mm ile yönlendirildi, sonra sığan yerde genişletildi: besleme/hoparlör ağları için hedef 3,0 mm, diğerleri 2,5 mm; sığmayan yerlerde daha ince kalır (gerçek değerler: `inceleme/ag_iz_genislikleri.tsv`).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,5 mm — kartta 1,5 mm altında bakır yok —, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pininden aşağı sabit GND saplaması (yönlendirmede 2 mm ayrılır, sonra genişletilebilir): sıkışık TO-220 pin dizisinde kaplamanın pine ulaşmasını garanti eder.
- Teller üst yüzde (F.Cu) çizili. Kural: her tel TEK düz parça, en fazla 25 mm; hiçbir komponente (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez (`araclar/telkural.py` ile denetlendi).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm: RN boşta pin; köprü olsa da devre değişmez.
- `lib_footprint_mismatch` yok sayıldı: KiCad kütüphanesi ile karttaki ayak izleri arasındaki fark kasıtlı (pedler büyütüldü, ortak delik yok; tüm tel uçları geçiş deliği).

## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8, 3296W trimer ve LED: 2,54 mm aralıkta ped 1,74 mm (aradaki boşluk tam 0,8 mm).

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça teldir (GÜÇ TELİ yazanlar kalın kablo, ötekiler zil teli). Montajdan sonra her GND telinin iki ucunu multimetreyle kontrol edin. Uçlar geçiş deliği ya da (ortak delikli) ped; aradaki noktalar büküm noktasıdır (delik yok).

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(RV2-Pad2) | 134.6, 111.5 | — | 150.4, 111.5 | 15.8 |  |
| T2 | GND | 126.0, 114.0 | — | 141.3, 114.3 | 15.3 | ZORUNLU: GND adalarını birleştirir |
| T3 | GND | 92.0, 66.0 | — | 78.0, 66.0 | 14.0 | ZORUNLU: GND adalarını birleştirir |
| T4 | GND | 152.0, 20.0 | — | 152.3, 30.3 | 10.3 | ZORUNLU: GND adalarını birleştirir |
| T5 | GND | 188.1, 24.6 | — | 196.7, 23.9 | 8.7 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımı; yanındaki paralel tel ile çift |
| T6 | GND | 136.0, 66.0 | — | 142.3, 60.1 | 8.6 | ZORUNLU: GND adalarını birleştirir |
| T7 | GND | 58.0, 100.0 | — | 52.0, 106.0 | 8.5 | ZORUNLU: GND adalarını birleştirir |
| T8 | GND | 194.0, 59.0 | — | 202.0, 59.0 | 8.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımı; yanındaki paralel tel ile çift |
| T9 | GND | 64.0, 66.0 | — | 64.0, 74.0 | 8.0 | ZORUNLU: GND adalarını birleştirir |
| T10 | GND | 32.7, 34.8 | — | 40.0, 36.0 | 7.4 | ZORUNLU: GND adalarını birleştirir |
| T11 | GND | 116.0, 74.0 | — | 122.0, 78.0 | 7.2 | ZORUNLU: GND adalarını birleştirir |
| T12 | GND | 74.8, 97.3 | — | 76.0, 104.0 | 6.8 | ZORUNLU: GND adalarını birleştirir |
| T13 | Net-(P2-Pin_1) | 85.0, 97.3 | — | 86.6, 104.0 | 6.8 |  |
| T14 | GND | 189.3, 28.5 | — | 196.0, 28.0 | 6.7 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımı; yanındaki paralel tel ile çift |
| T15 | GND | 105.6, 80.2 | — | 112.0, 80.0 | 6.4 | ZORUNLU: GND adalarını birleştirir |
| T16 | GND | 194.0, 62.0 | — | 200.0, 64.0 | 6.3 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımı; yanındaki paralel tel ile çift |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)
- `onizleme.png` — kart önizlemesi
