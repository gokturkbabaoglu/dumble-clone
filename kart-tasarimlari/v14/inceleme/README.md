# Kart v14 — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-30 · Durum: **HOLD** (baskı denenmedi)

v14 (2. adım, 4. aşama): deney/adim4/n2 m81 (tavlamada TDA2003/giriş katı/U1 bypass ağlarına yüksek ağırlık, GND izle yönlendirme NO_GND=0, U1 oval kaçışları sabit) + elle düzeltmeler: U2± izleri silinip Freerouting ikinci geçişle yeniden yönlendirildi (U2.2 açığı kapandı, tel eklenmeden); oval pedlere giren GND izleri silindi (dolgu bağlıyor), 1,6 mm GND parçaları 2,0'a; U1.8 kuzey ucundan dik çıkış, TR1.1 batı ucundan giriş, D2.2 güney ucundan aşağı ve y=123,9 boyunca; TR1 yanındaki 48 mm'lik GND izi silindi (dolgu bağlıyor); mükerrer 2 iz. 13 tel (v13: 19). AÇIK KALANLAR: (1) tel 13 (hedef ≤8); (2) hoparlör teli (C25-Pad2, 17 mm) GÜÇ TELİ deliğine sığmadı, zil teli — montajda kalın kablo önerilir ama delik 0,9 mm; (3) TB1.2–TB2.2–C7.2 arasında GND izi yok, bağlantı yalnız kaplamadan; (4) kaplamada sol (TR1/Q1/C9 çevresi), orta üst ve alt ortada bakırsız büyük alanlar var (ada temizleme); (5) güç bölümü tavlamadan, elle düzenlenmedi — v13 incelemesindeki TDA2003 toprak yolu sorunu bu kartta da olabilir.

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 116.5 mm |
| En ince alt iz | 2.0 mm |
| İz genişliği dağılımı (uzunluk) | 2.0 mm: %78.4, 2.5 mm: %21.6 |
| ≥ 2 mm iz oranı | %100.0 |
| Atlama teli | 13 tel (13 düz parça, toplam 158 mm), 24 tel deliği (Ø2,6 mm ped / 0,9 mm delik; GÜÇ tellerinde Ø3,2 / 1,3 mm) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 208 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |
| Freerouting | seçilen üst yüz maliyeti 15 (2 deneme) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm, kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- **Sabit iz genişliği** (boğum yok, her iz baştan sona tek genişlik): güç izleri 2,5 mm (V12, V2, V3, besleme girişi TB1→F1→anahtar→D1, TDA2003 çıkışı → C25 → hoparlör/J2/TB2), geri kalan her şey 2,0 mm. İstisnalar: V2'nin U1.6 pedine giren son parçası 2,0 mm; TDA2003 geri besleme kolu U2.4 → R25 (akımı ihmal edilir, hoparlör yolu değil) 2,0 mm, U2'nin üst sırasının üstünden geçer.
- 2,54 mm aralıklı parçalarda (U1 DIP-8, TR1 3296W, D2 LED) **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik; iz 2,0 mm kalır ve pede **uzun ucundan** girer (iz ucu ped merkezinden ~1,6 mm uzakta, ped ucunda biter; merkeze kadar giderse komşu pede 0,74 mm kalırdı). Pinler arasından iz geçmez.
- TDA2003 (U2) pedi 2,6×3,4 mm oval; aynı sıradaki pedler arası 0,8 mm, çaprazda ~0,76 mm (DRU istisnası 0,7 mm — kullanıcının verdiği ped ölçüsünden). Diğer bütün pedler bağlandıkları izden geniş (J2.R 2,6 mm > 2,5 mm hoparlör izi).
- Damla birleşimi (teardrop) ve sonradan ped büyütme bu sürümde YOK (tek genişlik ve oval ped kuralı).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,5 mm — kartta 1,5 mm altında bakır yok —, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pini kaplamaya doğrudan bağlı (ayrı saplama izi yok).
- Teller üst yüzde (F.Cu) çizili. Kural: her tel TEK düz parça, **yalnız yatay ya da dikey**, en fazla 25 mm; hiçbir komponente (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez (`araclar/telkural.py` ile denetlendi).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm (R pedi 2,6 mm'ye büyüdü, ~0,15 mm): RN boşta pin; köprü olsa da devre değişmez.
- Jak çevresi (J1/J2 courtyard içi) bakır–kenar 0,2 mm: J2.S pedi zaten kenara ~0,25 mm; pede giren iz de o bölgede.
- U2 (TDA2003) kendi pedleri arası 0,7 mm (çapraz komşu ~0,76 mm).
- `lib_footprint_mismatch` yok sayıldı: bazı tel uçları parça pedinin deliğini paylaşıyor (delik 1,2 mm'ye büyütüldü; tel ve bacak aynı delikte lehimlenir). Listesi aşağıda.

- Ayrıca yok sayılanlar: `missing_courtyard` (vida delikleri ve tel pedleri gibi gövdesiz öğeler), `track_not_centered_on_via` (tel deliğine bağlanan alt saplama eksenden kayık ama bakırla tam örtüşüyor), `footprint_filters_mismatch` / `footprint_type_mismatch` (kütüphane meta verisi; şema eşliğini etkilemez).
### Ortak delikli pedler (tel ucu + parça bacağı aynı delikte, delik 1,2 mm)

- R19.2 (138.0, 92.7)
- R31.2 (157.5, 87.8)

## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8 (U1), 3296W trimer (TR1) ve LED (D2): oval ped 1,6×3,6 mm, delik 0,8 mm (pedler arası 0,94 mm). LED: K (kısa bacak) SOLDA.

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça teldir (GÜÇ TELİ yazanlar kalın kablo, ötekiler zil teli). Montajdan sonra her GND telinin iki ucunu multimetreyle kontrol edin. Uçların ikisi de geçiş deliği; teller düz (büküm yok). Tel numaraları `06-teller-ustten.pdf` içinde tellerin yanında yazar.

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(RV2-Pad2) | 154.0, 114.5 | — | 130.0, 114.5 | 24.0 |  |
| T2 | GND | 181.0, 49.0 | — | 181.0, 30.0 | 19.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T3 | Net-(C25-Pad2) | 184.0, 98.5 | — | 201.0, 98.5 | 17.0 |  |
| T4 | Net-(Q1-G) | 43.0, 70.0 | — | 43.0, 54.0 | 16.0 |  |
| T5 | GND | 79.5, 114.0 | — | 94.0, 114.0 | 14.5 | ZORUNLU: GND adalarını birleştirir |
| T6 | GND | 157.5, 87.8 | — | 167.1, 87.8 | 9.6 | ZORUNLU: GND adalarını birleştirir |
| T7 | Net-(P2-Pin_1) | 75.5, 89.0 | — | 75.5, 98.5 | 9.5 |  |
| T8 | Net-(U1-BYPASS) | 77.0, 56.5 | — | 77.0, 66.0 | 9.5 |  |
| T9 | Net-(R19-Pad2) | 129.7, 92.7 | — | 138.0, 92.7 | 8.3 |  |
| T10 | Net-(C9-Pad2) | 59.5, 114.0 | — | 59.5, 106.0 | 8.0 |  |
| T11 | GND | 197.0, 27.0 | — | 189.0, 27.0 | 8.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T12 | GND | 112.5, 99.5 | — | 120.0, 99.5 | 7.5 | ZORUNLU: GND adalarını birleştirir |
| T13 | Net-(R23-Pad1) | 160.8, 71.2 | — | 160.8, 64.7 | 6.6 |  |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)
- `onizleme.png` — kart önizlemesi
