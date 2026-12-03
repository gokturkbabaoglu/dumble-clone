# Kart v12-final — 12 V gitar amfisi, tek yüz (B.Cu)

Üretim: 2026-11-29 · Durum: **HOLD** (baskı denenmedi)

v12-final (1. adım), 2. inceleme düzeltmeleri: U1.5'e C14 izi artık pedin yanına değmeden satır arasından gelip ped ucundan giriyor (ovalkontrol.py yandan temas da denetliyor; 8 giriş, 0 hata). D2 altındaki 1,40 mm kaplama boğazı kaldırıldı (D2 altına dolgu yasağı). Kulaklık dönüşü Net-(J2-PadS) 2,0 mm (hoparlör yolu değil). Tel etiketleri kendi teline belirgin biçimde daha yakın (3. incelemeden sonra T14 ve T6 GÜÇ etiketleri de taşındı). AÇIK KALANLAR: (1) C1 (2200 µF) GND'si tek zil teline bağlı — (143,5; 40)–(153,5; 40) teli; kalın kablo ya da ikinci tel sığmadı; montajda iki ucunu da ölçün. (2) GND kaplamasında pedlerin/montaj deliklerinin kenar şeridiyle buluştuğu yerlerde 1,5 mm'den ince çıkmaz sivri uçlar var (araclar/darserit.py: 8 küçük bölge, 0,17–0,7 mm², bağlantı taşımıyor). Kart 185×116,5 mm: küçültme 92–112 mm denendi, sabit genişlikle tam bağlı kart çıkmadı.

## Özet

| Konu | Değer |
|---|---|
| Kart boyutu | 185.0 × 116.5 mm |
| En ince alt iz | 2.0 mm |
| İz genişliği dağılımı (uzunluk) | 2.0 mm: %72.8, 2.5 mm: %27.2 |
| ≥ 2 mm iz oranı | %100.0 |
| Atlama teli | 17 tel (17 düz parça, toplam 193 mm), 34 tel deliği (Ø2,6 mm ped / 0,9 mm delik; GÜÇ tellerinde Ø3,2 / 1,3 mm) |
| DRC | 0 ihlal, 0 bağlantısız, şema eşliği 0 |
| Serigrafi uyarısı | 207 (baskıda serigrafi yok; yalnız yerleşim PDF'ini etkiler) |
| Freerouting | seçilen üst yüz maliyeti 30 (2 deneme) |

## Kurallar (kullanıcı) ve uygulanışı

- Şema ve parça listesi değişmedi: `amfi_yeni.kicad_sch` kaynaktan aynen kopyalandı; DRC şema eşliği 0.
- Boşluk ≥ 0,8 mm, kenar ≥ 1 mm, halka ≥ 0,35 mm (`amfi_yeni.kicad_dru`).
- **Sabit iz genişliği** (boğum yok, her iz baştan sona tek genişlik): güç izleri 2,5 mm (V12, V2, V3, besleme girişi TB1→F1→anahtar→D1, TDA2003 çıkışı → C25 → hoparlör/J2/TB2), geri kalan her şey 2,0 mm. İstisnalar: V2'nin U1.6 pedine giren son parçası 2,0 mm; TDA2003 geri besleme kolu U2.4 → R25 (akımı ihmal edilir, hoparlör yolu değil) 2,0 mm, U2'nin üst sırasının üstünden geçer.
- 2,54 mm aralıklı parçalarda (U1 DIP-8, TR1 3296W, D2 LED) **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik; iz 2,0 mm kalır ve pede **uzun ucundan** girer (iz ucu ped merkezinden ~1,6 mm uzakta, ped ucunda biter; merkeze kadar giderse komşu pede 0,74 mm kalırdı). Pinler arasından iz geçmez.
- TDA2003 (U2) pedi 2,6×3,4 mm oval; aynı sıradaki pedler arası 0,8 mm, çaprazda ~0,76 mm (DRU istisnası 0,7 mm — kullanıcının verdiği ped ölçüsünden). Diğer bütün pedler bağlandıkları izden geniş (J2.R 2,6 mm > 2,5 mm hoparlör izi).
- Damla birleşimi (teardrop) ve sonradan ped büyütme bu sürümde YOK (tek genişlik ve oval ped kuralı).
- GND: alt yüz bakır kaplama (boşluk 0,8 mm, en ince dolgu şeridi 1,5 mm — kartta 1,5 mm altında bakır yok; tek istisna aşağıdaki 'açık kalanlar'daki pede yapışık sivri uçlar —, pedlere tam bağlantı — termal kol yok). U2.3 (TDA2003 GND) pini kaplamaya doğrudan bağlı (ayrı saplama izi yok).
- Teller üst yüzde (F.Cu) çizili. Kural: her tel TEK düz parça, **yalnız yatay ya da dikey**, en fazla 25 mm; hiçbir komponente (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez (`araclar/telkural.py` ile denetlendi).

## Bilinçli DRC istisnaları

- J1/J2 ön panel jak pedleri kart kenarına 1 mm'den yakın (jak gövdesi panele dayanıyor; fiziksel zorunluluk).
- J2 (PJ-324M) R–RN pedleri arası < 0,8 mm (R pedi 2,6 mm'ye büyüdü, ~0,10 mm): RN boşta pin; köprü olsa da devre değişmez. Kural dosyasındaki 0,1 mm istisnası yalnız RN ile J2.R'nin ağı (Net-(C25-Pad2)) arasında geçerli; diğer ağlar RN'ye karşı 0,8 mm ile denetlenir.
- Jak çevresi (J1/J2 courtyard içi) bakır–kenar 0,2 mm: J2.S pedi zaten kenara ~0,25 mm; pede giren iz de o bölgede.
- U2 (TDA2003) kendi pedleri arası 0,7 mm (çapraz komşu ~0,76 mm).
- `lib_footprint_mismatch` yok sayıldı: KiCad kütüphanesi ile karttaki ayak izleri arasındaki fark kasıtlı (pedler büyütüldü, ortak delik yok; tüm tel uçları geçiş deliği).

- Ayrıca yok sayılanlar: `missing_courtyard` (vida delikleri ve tel pedleri gibi gövdesiz öğeler), `track_not_centered_on_via` (tel deliğine bağlanan alt saplama eksenden kayık ama bakırla tam örtüşüyor), `footprint_filters_mismatch` / `footprint_type_mismatch` (kütüphane meta verisi; şema eşliğini etkilemez).
## Montaj notları (ayak izi geometrisi değişenler)

- **Q1 BF245B (TO-92) — DİKKAT, bacak sırası:** şema sembolü G-S-D (1=G, 2=S, 3=D); kartta pedlerin yanında **G / S / D** yazar. BF245'in bacak sırası üreticiye göre değişir (NXP/Philips BF245A/B/C: düz yüz önde 1=D, 2=S, 3=G). Takmadan önce elinizdeki parçanın veri sayfasına bakın ve **D bacağını D pedine, G bacağını G pedine** takın; gerekirse transistörü 180° çevirin. S her zaman ortadaki (2,54 mm geriye bükülen) bacaktır. Üçgen dizilim, ped Ø2,5 mm.
- **Küçük elektrolitikler (Ø5 / Ø6,3):** bacak aralığı 3,5 mm (bacaklar hafifçe açılır). Ayak izi adları şemayla eşleşsin diye eski adlarıyla duruyor.
- DIP-8 (U1), 3296W trimer (TR1) ve LED (D2): oval ped 1,6×3,6 mm, delik 0,8 mm (pedler arası 0,94 mm). LED: K (kısa bacak) SOLDA.

## Atlama telleri (fiziksel tel bazında, üstten bakış, mm)

Her satır tek parça teldir (GÜÇ TELİ yazanlar kalın kablo, ötekiler zil teli). Montajdan sonra her GND telinin iki ucunu multimetreyle kontrol edin. Uçların ikisi de geçiş deliği; teller düz (büküm yok). Tel numaraları `06-teller-ustten.pdf` içinde tellerin yanında yazar.

| # | Ağ | Uç 1 | Büküm noktaları | Uç 2 | Uzunluk | Not |
|---|---|---|---|---|---|---|
| T1 | Net-(RV2-Pad2) | 154.0, 114.5 | — | 133.0, 114.5 | 21.0 |  |
| T2 | Net-(C10-Pad2) | 90.5, 102.5 | — | 73.5, 102.5 | 17.0 |  |
| T3 | GND | 204.0, 23.0 | — | 187.0, 23.0 | 17.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T4 | Net-(C11-Pad2) | 77.6, 69.4 | — | 62.8, 69.4 | 14.8 |  |
| T5 | GND | 156.0, 19.5 | — | 156.0, 31.5 | 12.0 | ZORUNLU: GND adalarını birleştirir |
| T6 | GND | 197.0, 32.0 | — | 185.0, 32.0 | 12.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T7 | GND | 201.0, 64.0 | — | 190.0, 64.0 | 11.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T8 | Net-(D2-A) | 196.4, 104.8 | — | 196.4, 115.0 | 10.3 |  |
| T9 | GND | 80.0, 97.5 | — | 90.0, 97.5 | 10.0 | ZORUNLU: GND adalarını birleştirir |
| T10 | GND | 130.0, 111.5 | — | 140.0, 111.5 | 10.0 | ZORUNLU: GND adalarını birleştirir |
| T11 | GND | 153.5, 40.0 | — | 143.5, 40.0 | 10.0 | ZORUNLU: GND adalarını birleştirir |
| T12 | GND | 66.0, 109.5 | — | 56.5, 109.5 | 9.5 | ZORUNLU: GND adalarını birleştirir |
| T13 | GND | 114.0, 77.5 | — | 122.0, 77.5 | 8.0 | ZORUNLU: GND adalarını birleştirir |
| T14 | GND | 197.0, 27.0 | — | 189.0, 27.0 | 8.0 | ZORUNLU: GND adalarını birleştirir |
| T15 | GND | 202.0, 60.0 | — | 194.0, 60.0 | 8.0 | **GÜÇ TELİ** — ≥0,5 mm² kablo (delik Ø1,3), güç katı GND akımını taşır |
| T16 | GND | 100.0, 22.0 | — | 100.0, 29.5 | 7.5 | ZORUNLU: GND adalarını birleştirir |
| T17 | GND | 105.5, 81.5 | — | 112.0, 81.5 | 6.5 | ZORUNLU: GND adalarını birleştirir |

## Dosyalar

- `amfi_yeni.kicad_pro` — KiCad 10 projesi (sürüm klasörünün kökünde; inceleme paketine kopyalanmaz) (şema + kart + `amfi_yeni.pretty`)
- `ev-baskisi/01-alt-bakir-LAZER-negatif-aynali.*` — **lazer için** (siyah = boyanın yakılacağı, bakırsız alan; aynalı). %100 ölçek, 50 mm cetveli kumpasla ölç.
- `ev-baskisi/02`, `03` — pozitif kontrol çıktıları; `04` yerleşim; `05` delik haritası + `.drl`; `06` teller
- `inceleme/RAPOR.md` — bağımsız Claude oturumunun manuel inceleme raporu (inceleme bittikten sonra oluşur)
- `onizleme.png` — kart önizlemesi
