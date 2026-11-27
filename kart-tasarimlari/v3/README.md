# Kart v3 — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-27 · Durum: **HOLD** (baskı denenmedi)

v3 — v2 inceleme raporuna göre: (1) Q1 G/S/D harfleri pedlerin dış tarafına taşındı (yerleşim PDF'inde okunur). (2) Tel tablosu fiziksel tel bazında: uçlar (delik/ped), büküm noktaları, gerçek uzunluk; GND adalarını birleştiren teller ZORUNLU diye işaretli. (3) BİLİNEN EKSİK — güç katı GND'si: U2.3 (TDA2003 GND), C1−, C6, C23, R24 ayrı bir kaplama adasında ve ana GND'ye yalnız T10 ve T11 telleriyle bağlı; bu iki tel MUTLAKA takılmalı, mümkünse kalın (≥0,8 mm) bakır tel kullanın. Bakır kopru denendi (V12'yi yeniden yönlendirme, sinyal izini köprüleme) ama tek yüzde yerleşim değişmeden çözülemedi. (4) Hoparlör çıkışı (U2.4→C25, T1+T5) ve J2.TN→TB2 (T2) telden; V12 yer yer 1,5–1,6 mm. Bakır yol/kart değişmedi (v2 ile aynı bakır).

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 96.0 mm |
| En ince alt iz | 1.5 mm |
| İz genişliği dağılımı (uzunluk) | 1.5 mm: %19.6, 1.6 mm: %11.8, 1.8 mm: %8.0, 2.0 mm: %7.3, 2.2 mm: %0.0, 2.5 mm: %49.1, 3.0 mm: %4.2 |
| ≥ 2 mm iz oranı | %60.6 |
| Atlama teli | 12 tel (19 düz parça, toplam 196 mm), 21 tel deliği (Ø2,6 mm ped / 0,9 mm delik) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 208 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |
| Freerouting | seçilen üst yüz maliyeti 60 (2 deneme) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm (genişletmede önce ≥ 1,0 mm denendi), kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- İzler 1,5 mm ile yönlendirildi, sonra sığan yerde genişletildi: besleme/hoparlör ağları için hedef 3,0 mm, diğerleri 2,5 mm; sığmayan yerlerde daha ince kalır (gerçek değerler: `inceleme/ag_iz_genislikleri.tsv`).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince şerit 1,5 mm, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pininden aşağı sabit GND saplaması (yönlendirmede 2 mm ayrılır, sonra genişletilebilir): sıkışık TO-220 pin dizisinde kaplamanın pine ulaşmasını garanti eder.
- Teller üst yüzde (F.Cu) çizili; parça gövdeleri üst yüzde yasak bölge (tel/geçiş giremez).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm: RN boşta pin; köprü olsa da devre değişmez.
- `lib_footprint_mismatch` yok sayıldı: bazı tel uçları parça pedinin deliğini paylaşıyor (delik 1,2 mm'ye büyütüldü; tel ve bacak aynı delikte lehimlenir). Listesi aşağıda.

### Ortak delikli pedler (tel ucu + parça bacağı aynı delikte, delik 1,2 mm)

- R25.1 (181.5, 43.5)
- R25.2 (181.5, 53.7)
- R29.1 (159.5, 111.5)

## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8, 3296W trimer ve LED: 2,54 mm aralıkta ped 1,74 mm (aradaki boşluk tam 0,8 mm).

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça zil telidir. Uçlar geçiş deliği ya da (ortak delikli) ped; aradaki noktalar büküm noktasıdır (delik yok).

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(C25-Pad1) | 181.5, 53.7 | — | 183.7, 92.1 | 38.5 |  |
| T2 | Net-(TB2-Pin_1) | 204.7, 105.3 | 208.0, 105.3; 210.1, 107.5; 210.1, 112.5; 205.3, 117.3 | 185.8, 117.3 | 37.6 |  |
| T3 | Net-(R19-Pad2) | 123.3, 86.9 | 123.1, 104.2 | 131.8, 106.6 | 26.4 |  |
| T4 | Net-(R13-Pad2) | 98.2, 102.4 | — | 99.9, 83.7 | 18.8 |  |
| T5 | Net-(C25-Pad1) | 185.1, 53.7 | 184.8, 47.9 | 193.5, 39.1 | 18.2 |  |
| T6 | Net-(P2-Pin_1) | 84.7, 110.5 | — | 80.8, 99.8 | 11.4 |  |
| T7 | Net-(U2--) | 177.9, 36.0 | 177.9, 40.0 | 181.5, 43.5 | 9.0 |  |
| T8 | Net-(J2-PadS) | 166.0, 117.5 | — | 159.5, 111.5 | 8.8 |  |
| T9 | GND | 58.0, 74.0 | — | 64.0, 78.0 | 7.2 | ZORUNLU: GND adalarını birleştirir |
| T10 | GND | 165.9, 58.2 | — | 162.0, 64.0 | 7.0 | ZORUNLU: GND adalarını birleştirir |
| T11 | GND | 149.6, 38.8 | — | 153.8, 44.2 | 6.9 | ZORUNLU: GND adalarını birleştirir |
| T12 | Net-(C10-Pad2) | 78.5, 102.4 | — | 80.2, 108.3 | 6.1 |  |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu
- `onizleme.png` — kart önizlemesi
