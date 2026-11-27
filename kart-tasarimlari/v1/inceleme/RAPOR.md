# Bağımsız PCB inceleme raporu: 12 V gitar amfisi, tek yüzlü kart (v1/v6 serisi)

## 1. Özet ve karar

Kart şemaya uyuyor. Ped tablosunda (`pedler.tsv`) her ped netlist'teki doğru ağda, bunu tüm parçalar için tek tek kontrol ettim. Pin eşlemeleri (LM386, TDA2003, diyot, LED, elektrolitik kutupları) doğru. DRC'de bakır ihlali ve bağlantısız eleman yok.

Yine de dört sorun var:
- **Q1 (BF245B):** Ayak izindeki pin sırası G-S-D. Gerçek BF245 ise 1=D, 2=S, 3=G. Gate ile drain yer değiştiriyor.
- **Teller ile parça bacakları aynı deliği paylaşıyor:** Bu delikler 0,8 mm. README "1,2 mm'ye büyütüldü" diyor ama bu doğru değil.
- **Hoparlör akımı çoğunlukla zil telinden geçiyor:** U2.4'ten C25'e kadar bakır yol yok, akım yaklaşık 58 mm telden geçiyor.
- **V12 besleme yolu dolambaçlı ve ince:** Yaklaşık 86 mm uzunlukta ve bazı yerleri 1,5–1,6 mm.

**Karar: KRİTİK.** Q1'in bacak sırası düzeltilmeden ya da açıkça montaj notu eklenmeden baskıya geçilmemeli. Diğer maddeler "düzeltme gerek" düzeyinde.

## 2. Düzeltme kontrolü

`ONCEKI_RAPOR.md` yok. `RAPOR.md` gerçek bir inceleme değil, başarısız bir çalıştırmanın hata çıktısı (satır 3–4: `Error: Input must be provided…`). Bu yüzden A ve C bölümleri **uygulanamaz**: kontrol edilecek önceki bulgu yok.

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **KRİTİK** | **Q1'de gate ile drain yer değiştiriyor.** Şemada Q1 için `Q_NJFET_GSD` sembolü kullanılmış: pin 1 = G, 2 = S, 3 = D. Ayak izinde de ped 1 Q1-G ağında, ped 3 Q1-D ağında. Gerçek BF245A/B/C'de (TO-92, düz yüz öne bakarken) ise 1 = Drain, 2 = Source, 3 = Gate. Transistör düz yüzü serigrafideki yöne bakacak şekilde takılırsa G ile D yer değiştirir ve giriş katı çalışmaz. Source orta bacakta olduğu için o doğru kalıyor. | `netlist.net` 6202–6260 (Q1 pin 1 = G_1, 3 = D_3); `pedler.tsv` 84–86; `TO-92_Inline_Wide.kicad_mod` satır 59 (düz yüz +y yönünde) ve 195–221 (pedler) | En sağlam çözüm: sembolü `Q_NJFET_DSG` yapmak ya da ayak izinde ped 1 ile 3'ü değiştirmek. Şema değişmeyecekse yerleşim PDF'ine ve README'ye "Q1 180° ters takılır, orta bacak düz yüz tarafına bükülür" notu eklenmeli. Takmadan önce elinizdeki parçanın veri sayfasından bacak sırasını kontrol edin. |
| 2 | **ÖNEMLİ** | **Teller parça bacaklarıyla aynı 0,8 mm deliği paylaşıyor.** README "delik 1,2 mm'ye büyütüldü" diyor, ama kartta 1,2 mm delik yalnız C1 ve C25'te var. Tel uçlarının girdiği deliklerin hepsi 0,8 mm: R25.1 (W5), R25.2 (W6), R19.2 (W16), R20.1 (W15), R13.2 (W24). 0,6 mm'lik direnç bacağı ile 0,5 mm'lik zil teli 0,8 mm'lik delikten birlikte geçmez. Ayrıca `lib_footprint_mismatch` kontrolü bu yanlış gerekçeyle kapatılmış. | `amfi_yeni.kicad_pcb`: R25 (satır 16110'dan başlıyor) delikleri 16263/16272'de 0,8 mm; R20 2802/2811, R19 13978/13987, R13 32285/32294 hepsi 0,8 mm; 1,2 mm delik yalnız 19810/19820 (C1) ve 25027/25037 (C25). `pedler.tsv` R13/R19/R20/R25 = 0,80. `README.md` satır 32. | Bu tel uçlarına ayrı geçiş deliği koyun ya da bu pedlerin deliklerini gerçekten 1,2–1,3 mm yapın. Halka genişliği Ø3,6 mm'lik pedde yeterli kalır. README'yi düzeltin. |
| 3 | **ÖNEMLİ** | **Hoparlör yolunun büyük kısmı zil teli.** Çıkış ağında (Net-(C25-Pad1)) U2.4 ile C25+ arasında hiç alt yüz bakırı yok. Akım şöyle akıyor: U2.4 → geçiş deliği (193.5, 39.1) → W11-W12-W8-W7-W10-W13-W9 → geçiş deliği (183.7, 92.1) → C25. Bu ~58 mm tel, W9 tek başına 36,2 mm. Hoparlör tarafında da J2.TN → TB2.1 arasında W26–W30 (37,6 mm tel, 2 geçiş deliği) var. Toplamda hoparlör akımı ~96 mm telden ve 4 geçiş deliğinden geçiyor. Brifteki "hoparlör yolu kalın mı" sorusunun cevabı hayır. | `istatistik.json` teller; `ag_iz_genislikleri.tsv` satır 26–27 (B.Cu 24,6 mm, tel 60,2 mm) ve 54–55; `.kicad_pcb` 34275–34336 ve 34355–34403 | U2–C25–R27 yerleşimini yan yana getirip çıkışı ≥2,5 mm alt yüz bakırıyla yönlendirin. En azından W9 kısaltılmalı. Zil teli bu akıma elektriksel olarak dayanır (~5 mΩ) ama bu, "teller az ve kısa olmalı" kuralına aykırı. |
| 4 | **ÖNEMLİ** | **C25 çıkış telinde geçiş deliği olmayan bir T-birleşimi var.** (182.64, 54.80) noktasında üç tel parçası (W6, W10, W13) havada birleşiyor, orada geçiş deliği yok. Teldeki kırılma noktalarının (187.70, 44.87), (186.73, 44.87), (184.76, 46.84), (184.76, 52.67) da hiçbiri sabitlenmemiş. Tek parça zil teliyle bu şekil kurulamaz. | `istatistik.json` C25-Pad1 telleri; `.kicad_pcb` 34275–34336; geçiş deliği listesinde bu noktalar yok | Teli iki düz parçaya bölün: geçiş deliği 193.5 → R25.2 ve R25.2 → geçiş deliği 183.7. Ya da birleşime geçiş deliği koyun. Bkz. #2 (R25.2'nin deliği 0,8 mm). |
| 5 | **ÖNEMLİ** | **V12 besleme yolu dolambaçlı ve yer yer ince.** D1.K (185, 96.5) ile C1+ (173.5, 70) arası düz çizgide ~29 mm. Yol ise x≈150'ye kadar sapıp ~86 mm gidiyor. Bu yolun ~24 mm'si 1,5 mm, ~11 mm'si 1,6 mm genişlikte. C1'den C7'ye ve U2.5'e giden çapraz yol da (189.5, 54) → (173.5, 70) yalnız 1,6 mm. README'deki "besleme 3,0 mm" iddiası doğru değil. TB1 → F1 yolu da 2,0 mm. | `.kicad_pcb` 34443–34640 (ör. 34446, 34486, 34470, 34638 genişlik 1,5; 34502 genişlik 1,6); 35491–35504 (TB1, genişlik 2) | D1.K'den C7/U2.5 hattına doğrudan ≥2,5–3 mm bir yol açın. C1 ↔ C7 bağlantısını kalınlaştırın. |
| 6 | KÜÇÜK | **Teller çok ve uzun.** Fiziksel olarak 11 tel var (30 parça olarak listelenmiş), toplam ~215 mm. Uzun olanlar: W9 36,2 mm, W20 22,2 mm, R19-Pad2 zinciri (W14–W20) toplam 49 mm, W30 19,5 mm. Teller parça gövdesinin ya da başka bir pedin üstünden geçmiyor ve birbirini kesmiyor (aşağıya bakın). | `istatistik.json`; `hepsi_ustten.png` | Yerleşimi R19/R20/RV2 ve U2/C25 çevresinde sıkılaştırarak uzun telleri azaltın. |
| 7 | KÜÇÜK | **Geçiş deliği R29.1 pedinin üstüne biniyor.** Geçiş deliği (160, 113) ile R29.1 pedinin (159.5, 111.5) merkezleri arası 1,58 mm. Bakırlar üst üste geliyor (aynı ağ, DRC hatası değil). İki delik arasında yalnız ~0,73 mm malzeme kalıyor, elle delerken kopma riski var. | `.kicad_pcb` 35827 (geçiş deliği); `pedler.tsv` 129 | W25'i doğrudan R29.1 deliğine bağlayın (deliği büyüterek) ya da geçiş deliğini ≥4 mm uzağa taşıyın. |
| 8 | KÜÇÜK | **Bazı ped aralıkları tam alt sınırda.** DIP-8, TR1 (3296W) ve D2'de pedler arası boşluk tam 0,8 mm. Kural ≥0,8 mm olduğu için geçiyor, ama tercih edilen 1 mm'nin altında. Asitle aşındırmada köprü riski var. | `pedler.tsv` 60–61, 165–175 (ped 1,74 mm, aralık 2,54 mm) | Baskıdan sonra bu bölgeleri büyüteçle kontrol edin. Mümkünse U1 için soketsiz, oval ve daha dar ped kullanın. |
| 9 | NOT | **Giriş hattının konumu.** J1 → R5 → Q1 yolu sol tarafta (x 40–55). Güç ve çıkış katı sağda (x>150), aralarında ~100 mm var, bu iyi. Hoparlör dönüşü ve büyük akım taşıyan GND aynı bakır kaplamayı paylaşıyor. Ayrı yıldız noktası yok. | `pedler.tsv` konumları; `alt_bakir_ustten.png` | Uğultu/salınım olursa TB2.2 ve C1/C7 GND'sini U2.3'e kalın ve ayrı bir yolla bağlamayı düşünün. |
| 10 | NOT | **Montaj delikleri hiçbir ağa bağlı değil.** MH1–MH5'te bakır ped var ama ağ boş. Metal kasaya şasi topraklaması bu deliklerden olmayacak. | `pedler.tsv` 74–78 | İsteniyorsa bir MH'yi GND'ye bağlayın. |
| 11 | NOT | **ERC çıktısı.** Tüm uyarılar `lib_symbol_issues` (sistem sembol kütüphanesi bulunamadı). Gerçek bir elektriksel ERC hatası yok. | `erc.json`; `"type"` değeri lib_symbol_issues dışında olan kayıt yok | Bilgi amaçlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped karşılaştırması:** 50 ağın tamamında ve tüm parçalarda (yalnız istenen örneklem değil) her ped doğru ağda. Fazla ya da eksik ped yok. J2.RN boşta.
- **LM386 (U1):** 1 = R8 (GAIN), 2 = GND, 3 = +IN (P2/RV1 orta ucu/R7), 4 = GND, 5 = OUT (C14+/R9), 6 = /V2, 7 = BYPASS (C12+), 8 = C11− (GAIN). DIP yerleşimi standart: 1–4 alt sırada, 5 numara 4'ün karşısında, saat yönünün tersine.
- **TDA2003 (U2):** 1 = +IN (C22+), 2 = −IN (R25/R26), 3 = GND, 4 = OUT (C25+/R25/R27), 5 = /V12. Pin aralığı 1,7 mm, kademeli dizilim; aynı sırada 1,0 mm boşluk.
- **Elektrolitikler:** + ucu (ped 1, köşesi yuvarlatılmış kare) her birinde DC olarak yüksek tarafta: C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23, C25. C25'te + ucu U2 çıkışında, − ucu hoparlör/J2 tarafında.
- **Küçük elektrolitlerin bacak aralığı 3,5 mm** (v6 notuyla uyumlu): C3, C5, C8, C9, C11, C12, C14, C22, C23.
- **D1 (1N5822):** Katot /V12'de, anot P5'te (anahtar çıkışı); ters kutup korumasına uygun. D1-A ve P4/F1 yolları 3 mm.
- **D2 (LED):** Ped 1 = K → GND, ped 2 = A → R3 → V12. Ayak izi açıklaması "1=K".
- **Besleme sırası:** TB1.1 → F1 → P4 … P5 → D1 → V12, şemaya uygun.
- **Teller:** Her tel ucu (18 geçiş deliği ve 5 ped) telin ağıyla aynı ağda. Hesapladığım kadarıyla hiçbir tel parça gövdesinin (U2, C7, C1, C25, C24, R19, R23, R9, D2 vb.) ya da başka bir pedin üstünden geçmiyor ve teller birbirini kesmiyor. En yakın çift W21–W22, aralarında ~3 mm var.
- **DRC:** 208 ihlalin hepsi serigrafi (`silk_*`) türünde. `unconnected_items` ve `schematic_parity` boş.
- **Kenar boşlukları:** Kart sınırı 30–215 × 30–126 mm. Jaklar dışında kenara en yakın bakır R24.1 (~1,7 mm). J2.S kenara 0,2 mm, bu bilinen bir istisna.
- **Ön panel sırası korunmuş:** J1 (x≈41) → RV4 (64) → RV1 (86) → SW1 kablosu (P1 112) → RV2 (129) → RV3 (153) → J2 (175) → D2 (190) → güç anahtarı (P4/P5).
- **Lazer dosyası:** Aynalı (yazı ters, MH4/MH5 yer değiştirmiş görünüyor). Negatif mantıkta. 50 mm cetvel ve kart genişliği orantılı (~185 mm).
- **Halka genişliği:** En küçüğü geçiş deliklerinde: (2,6 − 0,9)/2 = 0,85 mm, sınır ≥0,35 mm.

## 5. Doğrulanamayanlar

- **BF245B bacak sırası (1=D, 2=S, 3=G):** Veri sayfası klasörde yok. #1'i bu üreticinin (NXP/Philips) veri sayfası bilgisine dayanarak yazdım. Kullanacağınız parçanın kendi veri sayfasıyla doğrulayın.
- **PJ-324M ve 6,35 mm jak pin konumları (T/R/S/TN):** `parca-gorselleri/` klasörü bu dizinde yok. Ayak izi geometrisini gerçek parçayla karşılaştıramadım.
- **TDA2003 soğutucusu:** U2 gövdesi kart üst kenarına ~0,7 mm uzakta (gövde y 30,67, kenar y 30). Soğutucu çizimi olmadığı için sığıp sığmadığını kontrol edemedim.
- **GND kaplamasındaki en ince şerit:** README 1,5 mm diyor. Görsellerde U1 ve U2 çevresinde dar şeritler görünüyor, ama ölçüp doğrulayamadım.
- **`sema.pdf`, `ev-baskisi/` altındaki PDF'ler ve `.drl`:** Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesi üzerinden kabul ettim; kaynağıyla karşılaştırma yapmadım.
- **`calistir.log`:** Boş, üretim adımlarına dair kayıt yok.