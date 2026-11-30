# Kart v13 — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-30 · Durum: **HOLD** (baskı denenmedi)

v13 (2. adım, sinyal akışı topolojisi, 4. aşama yöntemi), 1. inceleme düzeltmeleri: mükerrer 6 iz silindi; ana GND dönüşü TB1.2→C24.2→C7.2 ve U2.3→C23.2→C6.2 2,5 mm; TB1.2→TB2.2 hoparlör dönüş zinciri 2,0 mm KALDI (2,5'te R3/F1/TB2 pedlerine 0,8 mm kalmıyor); hoparlör teli T3 ve V12 köprü teli T16 GÜÇ TELİ (Ø3,2/1,3 delik, 1,6 mm); C1/C2/R1 adasını ana V12'ye bağlayan 18 mm'lik T4 (T16'dan çok akım taşır) ve iki V2 teli sığmadı, zil teli — T4'ü montajda yine de kalın kablo yapın, delik 0,9 mm'ye 0,5 mm² girmez: C1 tarafının yeri değişmeli; Q1 G/S/D ve tel numaraları kart üstünde (yayinla.sh). Kaynak: deney/adim4/a1c c64 + elle düzeltmeler (/V12 köprüsü x=163; oval pedlere giren GND izleri ve 1,6 mm kırıntılar silindi; U1.5/U1.8/D2.2 girişleri). AÇIK KALANLAR (yerleşimden, bu sürümde düzeltilmedi; 2. inceleme DÜZELTME GEREK): (0) EN ÖNEMLİ: TDA2003 toprağı (U2.3, C6.2, C23.2) ana dönüşe (C7.2, TB1.2) /V12 izi yüzünden kısa yoldan bağlı değil, akım ~110–140 mm dolaşıyor; tek tel ile kurala uygun köprü bulunamadı (adayların hepsi C6/C7 pedi üstünden geçiyor) — güç bölümü yeniden yerleşmeli; (1) tel 19 (hedef ≤8); (2) TDA2003 çevresi dağınık (C22/R24/C21, R25/R26/C23, R27/C24 U2'den uzak); (3) GND yıldız değil, hoparlör gidiş-dönüş ayrık; (4) giriş katı yolları uzun (Q1-G, C12–U1.7); (5) GND kaplamasında 1,5 mm altında 9 küçük bölge (en büyüğü C8 pedleri arası 2,5 mm²).

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 116.5 mm |
| En ince alt iz | 2.0 mm |
| İz genişliği dağılımı (uzunluk) | 2.0 mm: %80.1, 2.5 mm: %19.9 |
| ≥ 2 mm iz oranı | %100.0 |
| Atlama teli | 19 tel (19 düz parça, toplam 232 mm), 37 tel deliği (Ø2,6 mm ped / 0,9 mm delik; GÜÇ tellerinde Ø3,2 / 1,3 mm) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 209 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm, kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- **Sabit iz genişliği** (boğum yok, her iz baştan sona tek genişlik): güç izleri 2,5 mm (V12, V2, V3, besleme girişi TB1→F1→anahtar→D1, TDA2003 çıkışı → C25 → hoparlör/J2/TB2), geri kalan her şey 2,0 mm. İstisnalar: V2'nin U1.6 pedine giren son parçası 2,0 mm; TDA2003 geri besleme kolu U2.4 → R25 (akımı ihmal edilir, hoparlör yolu değil) 2,0 mm, U2'nin üst sırasının üstünden geçer.
- 2,54 mm aralıklı parçalarda (U1 DIP-8, TR1 3296W, D2 LED) **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik; iz 2,0 mm kalır ve pede **uzun ucundan** girer (iz ucu ped merkezinden ~1,6 mm uzakta, ped ucunda biter; merkeze kadar giderse komşu pede 0,74 mm kalırdı). Pinler arasından iz geçmez.
- TDA2003 (U2) pedi 2,6×3,4 mm oval; aynı sıradaki pedler arası 0,8 mm, çaprazda ~0,76 mm (DRU istisnası 0,7 mm — kullanıcının verdiği ped ölçüsünden). Diğer bütün pedler bağlandıkları izden geniş (J2.R 2,6 mm > 2,5 mm hoparlör izi).
- Damla birleşimi (teardrop) ve sonradan ped büyütme bu sürümde YOK (tek genişlik ve oval ped kuralı).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,5 mm — 1,5 mm altında yalnız 'açık kalanlar'daki küçük bölgeler var —, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pininden aşağı sabit GND saplaması: sıkışık TO-220 pin dizisinde kaplamanın pine ulaşmasını garanti eder.
- Teller üst yüzde (F.Cu) çizili. Kural: her tel TEK düz parça, **yalnız yatay ya da dikey**, en fazla 25 mm; hiçbir komponente (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez (`araclar/telkural.py` ile denetlendi).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm (R pedi 2,6 mm'ye büyüdü, ~0,15 mm): RN boşta pin; köprü olsa da devre değişmez.
- Jak çevresi (J1/J2 courtyard içi) bakır–kenar 0,2 mm: J2.S pedi zaten kenara ~0,25 mm; pede giren iz de o bölgede.
- U2 (TDA2003) kendi pedleri arası 0,7 mm (çapraz komşu ~0,76 mm).
- `lib_footprint_mismatch` yok sayıldı: bazı tel uçları parça pedinin deliğini paylaşıyor (delik 1,2 mm'ye büyütüldü; tel ve bacak aynı delikte lehimlenir). Listesi aşağıda.

- Ayrıca yok sayılanlar: `missing_courtyard` (vida delikleri ve tel pedleri gibi gövdesiz öğeler), `track_not_centered_on_via` (tel deliğine bağlanan alt saplama eksenden kayık ama bakırla tam örtüşüyor), `footprint_filters_mismatch` / `footprint_type_mismatch` (kütüphane meta verisi; şema eşliğini etkilemez).
### Ortak delikli pedler (tel ucu + parça bacağı aynı delikte, delik 1,2 mm)

- R29.1 (159.0, 97.5)

## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8 (U1), 3296W trimer (TR1) ve LED (D2): oval ped 1,6×3,6 mm, delik 0,8 mm (pedler arası 0,94 mm). LED: K (kısa bacak) SOLDA.

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça teldir (GÜÇ TELİ yazanlar kalın kablo, ötekiler zil teli). Montajdan sonra her GND telinin iki ucunu multimetreyle kontrol edin. Uçların ikisi de geçiş deliği; teller düz (büküm yok). Tel numaraları `06-teller-ustten.pdf` içinde tellerin yanında yazar.

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(Q1-D) | 59.5, 72.5 | — | 37.5, 72.5 | 22.0 |  |
| T2 | Net-(RV2-Pad2) | 126.5, 109.0 | — | 148.5, 109.0 | 22.0 |  |
| T3 | Net-(C25-Pad2) | 201.0, 103.5 | — | 182.0, 103.5 | 19.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), hoparlör akımını taşır |
| T4 | /V12 | 181.0, 45.0 | — | 163.0, 45.0 | 18.0 |  |
| T5 | Net-(C21-Pad1) | 139.0, 52.0 | — | 139.0, 34.5 | 17.5 |  |
| T6 | /V2 | 114.0, 24.5 | — | 129.0, 24.5 | 15.0 |  |
| T7 | Net-(C21-Pad1) | 138.5, 68.0 | — | 125.0, 68.0 | 13.5 |  |
| T8 | Net-(U1-BYPASS) | 66.0, 71.5 | — | 66.0, 59.0 | 12.5 |  |
| T9 | /V2 | 133.0, 28.5 | — | 144.5, 28.5 | 11.5 |  |
| T10 | Net-(Q1-D) | 37.5, 50.5 | — | 48.5, 50.5 | 11.0 |  |
| T11 | Net-(J2-PadS) | 159.0, 97.5 | — | 159.0, 108.0 | 10.5 |  |
| T12 | GND | 60.0, 79.5 | — | 70.0, 79.5 | 10.0 | ZORUNLU: GND adalarını birleştirir |
| T13 | GND | 65.0, 110.5 | — | 73.0, 110.5 | 8.0 | ZORUNLU: GND adalarını birleştirir |
| T14 | GND | 84.0, 83.5 | — | 92.0, 83.5 | 8.0 | ZORUNLU: GND adalarını birleştirir |
| T15 | GND | 145.5, 99.5 | — | 138.0, 99.5 | 7.5 | ZORUNLU: GND adalarını birleştirir |
| T16 | /V12 | 163.0, 41.5 | — | 163.0, 34.5 | 7.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), besleme akımını taşır |
| T17 | Net-(C19-Pad1) | 151.2, 65.7 | — | 151.2, 58.8 | 6.9 |  |
| T18 | Net-(C10-Pad2) | 89.2, 111.6 | — | 82.8, 111.6 | 6.3 |  |
| T19 | Net-(C19-Pad1) | 128.8, 79.2 | — | 122.6, 79.2 | 6.2 |  |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)
- `onizleme.png` — kart önizlemesi
