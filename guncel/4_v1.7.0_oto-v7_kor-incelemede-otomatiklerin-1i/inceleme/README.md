# Kart v7 — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-28 · Durum: **HOLD** (baskı denenmedi)

v7 = v6 + inceleme düzeltmeleri: (1) ucu parça pedinde biten 4 telin pedleri (R1.2, R21.1, R30.2, R27.2) 1,2 mm ortak deliğe çevrildi; (2) gereksiz T17 teli ve iki geçiş deliği kaldırıldı, J2.R bakırla düzgün T birleşimine bağlandı (2,0 mm, 45°); (3) README'deki kaplama şeridi ifadesi düzeltildi (1,0 mm). Teller 16 parça / 201,8 mm, 25 geçiş deliği; GND telleri 10 adet, 93,3 mm. BİLİNEN AÇIK: güç katı GND dönüşü (TB1.2 ↔ U2.3 adası ↔ TB2.2) hâlâ iki telden (T6, T13) geçiyor; V12 yolu U2.5'ten D1'e U2 GND adasını çevreliyor, tek yüzde çözümü güç katının yeniden yerleşimini gerektiriyor. 'Hoparlör ve güç girişi hatlarında tel yok' ifadesi yalnız sinyal/besleme tarafı içindir.

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 96.0 mm |
| En ince alt iz | 1.5 mm |
| İz genişliği dağılımı (uzunluk) | 1.5 mm: %5.3, 1.8 mm: %0.5, 2.0 mm: %74.1, 2.5 mm: %17.5, 3.0 mm: %2.5 |
| ≥ 2 mm iz oranı | %94.1 |
| Atlama teli | 16 tel (25 düz parça, toplam 202 mm), 25 tel deliği (Ø2,6 mm ped / 0,9 mm delik) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 210 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |
| Freerouting | seçilen üst yüz maliyeti 30 (2 deneme) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm (genişletmede önce ≥ 1,0 mm denendi), kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- İzler 1,5 mm ile yönlendirildi, sonra sığan yerde genişletildi: besleme/hoparlör ağları için hedef 3,0 mm, diğerleri 2,5 mm; sığmayan yerlerde daha ince kalır (gerçek değerler: `inceleme/ag_iz_genislikleri.tsv`).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,0 mm — kaplama yol değil alan olduğu için; 1,5 mm olursa kenar şeritleri kopup 3 bağlantı kopuyor —, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pininden aşağı sabit GND saplaması (yönlendirmede 2 mm ayrılır, sonra genişletilebilir): sıkışık TO-220 pin dizisinde kaplamanın pine ulaşmasını garanti eder.
- Teller üst yüzde (F.Cu) çizili; parça gövdeleri üst yüzde yasak bölge (tel/geçiş giremez).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm: RN boşta pin; köprü olsa da devre değişmez.
- `lib_footprint_mismatch` yok sayıldı: bazı tel uçları parça pedinin deliğini paylaşıyor (delik 1,2 mm'ye büyütüldü; tel ve bacak aynı delikte lehimlenir). Listesi aşağıda.

### Ortak delikli pedler (tel ucu + parça bacağı aynı delikte, delik 1,2 mm)

- R1.2 (141.8, 48.0)
- R21.1 (136.5, 90.5)
- R22.2 (158.2, 98.5)
- R30.2 (131.8, 96.5)
- R27.2 (195.8, 64.5)
- R29.2 (149.3, 111.5)
- R17.2 (156.0, 72.2)

## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8, 3296W trimer ve LED: 2,54 mm aralıkta ped 1,74 mm (aradaki boşluk tam 0,8 mm).

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça zil telidir. Uçlar geçiş deliği ya da (ortak delikli) ped; aradaki noktalar büküm noktasıdır (delik yok).

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(RV2-Pad2) | 151.3, 69.2 | 140.5, 69.2; 134.6, 75.2; 126.5, 75.2; 120.1, 81.6 | 120.1, 94.6 | 49.3 |  |
| T2 | Net-(C24-Pad1) | 195.8, 64.5 | 195.8, 46.7 | 192.2, 43.1 | 22.9 |  |
| T3 | GND | 146.0, 44.0 | 157.5, 45.0 | 154.0, 52.0 | 19.3 | ZORUNLU: GND adalarını birleştirir |
| T4 | GND | 170.0, 76.0 | — | 156.0, 72.2 | 14.5 | ZORUNLU: GND adalarını birleştirir |
| T5 | GND | 78.4, 97.6 | — | 90.0, 96.0 | 11.7 | ZORUNLU: GND adalarını birleştirir |
| T6 | GND | 184.7, 66.1 | — | 194.0, 68.0 | 9.5 | ZORUNLU: GND adalarını birleştirir |
| T7 | GND | 175.0, 62.4 | — | 166.0, 64.0 | 9.2 | ZORUNLU: GND adalarını birleştirir |
| T8 | Net-(C19-Pad2) | 131.8, 96.5 | 131.8, 94.2; 135.5, 90.5 | 136.5, 90.5 | 8.5 |  |
| T9 | /V2 | 141.8, 48.0 | 139.9, 46.1 | 135.1, 46.1 | 7.6 |  |
| T10 | GND | 150.0, 104.0 | — | 149.3, 111.5 | 7.5 | ZORUNLU: GND adalarını birleştirir |
| T11 | Net-(R22-Pad2) | 165.5, 98.3 | — | 158.2, 98.5 | 7.3 |  |
| T12 | GND | 74.5, 103.4 | — | 80.9, 100.1 | 7.2 | ZORUNLU: GND adalarını birleştirir |
| T13 | GND | 186.0, 92.0 | — | 192.0, 96.0 | 7.2 | ZORUNLU: GND adalarını birleştirir |
| T14 | GND | 108.0, 110.0 | — | 114.0, 106.0 | 7.2 | ZORUNLU: GND adalarını birleştirir |
| T15 | Net-(P2-Pin_1) | 82.7, 111.4 | — | 88.3, 107.8 | 6.7 |  |
| T16 | Net-(U2-+) | 161.3, 40.7 | — | 161.3, 46.9 | 6.2 |  |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)
- `onizleme.png` — kart önizlemesi
