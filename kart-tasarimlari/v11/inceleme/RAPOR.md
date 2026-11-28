# Bağımsız PCB inceleme raporu: kart v11

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` içindeki 50 ağın her düğümünü `pedler.tsv` ile tek tek karşılaştırdım; hepsi doğru ağda. GND'de 36 düğüm var, kartta da 36 GND pedi. LM386, TDA2003, Q1, elektrolitikler, D1 ve D2 pin/kutup olarak doğru.
- **v10'daki asıl bulgu düzeltilmiş.** Yeni kalın T9 teli, TB2.2 cebini D2-A izinin üstünden geçerek doğu GND adasına bağlıyor. Hoparlör dönüşü artık yalnız 1,6 mm'lik boğaza bağlı değil.
- **Ama bu düzeltme yeni bir kural ihlali getirmiş.** T5 güç telinin yeri değişmiş; şimdi T17 yedek teliyle **kesişiyor** ve T17'nin (194; 62) deliğinin neredeyse tam üstünden geçiyor. README'deki "telkural.py ile denetlendi" iddiası bu durumu yakalamamış.
- DRC: 207 kaydın hepsi serigrafi uyarısı (199 `silk_over_copper` + 8 `silk_edge_clearance`). Bağlantısız öğe yok, şema eşliği temiz. ERC: 122 kaydın hepsi `lib_symbol_issues`.

**Karar: DÜZELTME GEREK.** Tek gerekli düzeltme T17'yi kaldırmak ya da taşımak (bulgu #1). Elektriksel bir hata yok, çünkü iki tel de GND.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v10)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | Hoparlör GND cebi yalnız 1,6 mm'lik boğaza bağlıydı | **Düzeltildi** | • Yeni tel T9: (190,5; 114,5) → (199; 113), çizim genişliği 1,6 mm, vialar Ø3,2 / 1,3 mm (`.kicad_pcb` 35480–35487, 35656, 35712).<br>• Batı viası cebin içinde. Cep dolgusu x 188,3 ile 193,09 arasında; via çevresinde delik yok (41717–41745).<br>• Doğu viası, D2-A izinin doğu kenarına (x=195,87) 1,53 mm uzakta. Batı viası iz kenarına (x=193,89) 1,79 mm uzakta. İz: 37066, x=194,88, genişlik 1,98. Yani tel izin iki yanını bağlıyor.<br>• `.drl` 219 ve 221'de iki delik de var. |
| 2 | C25-Pad1 izinin bir bölümü 1,8 mm | **Aynı** | `.kicad_pcb` 36058, 36082 |
| 3 | Öteki GND telleri tek, 1,0 mm | **Aynı** | T2, T3, T7, T8, T10–T14 ve T16: 10 ince tel (`istatistik.json`, README 47–61) |
| 4 | T5 TB1 gövdesine 0,16 mm yaklaşıyordu | **Düzeltildi, ama yeni sorun var** | • T5 artık (190; 64) → (202; 60).<br>• Via kenarı y=65,6, TB1 fab çizgisi y=66,3: 0,7 mm. 2,4 mm'lik kablonun kenarı ise 1,1 mm uzakta.<br>• Bu değişiklikle T5 şimdi T17'yi kesiyor (yeni bulgu #1). |
| 5 | README ve PDF'teki artıklar | **Kısmen** | • README 62'de T17 artık "YEDEK" etiketli.<br>• Artık iz (segment) silinmiş, ama aynı yerde GND gözyaşı poligonu kalmış (bulgu #3).<br>• T6 etiketi C2'nin üstünden kalkmış, ama şimdi T4 etiketinin üstüne biniyor (bulgu #2). |
| 6 | 0,8–1 mm arası boşluklar | **Aynı** | Yeniden ölçtüm:<br>• (194; 62) viası ile C25-Pad2 izi: **0,83 mm**<br>• (200; 64) viası ile aynı iz: **0,89 mm**<br>İz: 36587, 36651. |
| 7 | Gürültü / yerleşim (NOT) | **Aynı** | `ag_iz_genislikleri.tsv` 22, 26 |
| — | Soğutucu kenardan taşıyor olabilir | **Doğrulanamadı** | `parca-gorselleri/` klasörde hâlâ yok (Glob listesi) |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **T5 güç teli ile T17 yedek teli kesişiyor; T5, T17'nin deliğinin üstünden geçiyor.**<br>• T5 hattı: y = 64 − (x−190)/3. T17 hattı: y = 62 + (x−194)/3.<br>• Kesişme noktası (195; 62,33). Bu nokta iki telin de uzunluğu içinde.<br>• T5'in orta çizgisi T17'nin (194; 62) via merkezine 0,63 mm uzakta. Via yarıçapı 1,3, T5'in çizim yarı genişliği 0,8 mm; yani kalın kablo T17'nin lehim noktasının üstüne oturuyor.<br>• Kullanıcı kuralı ihlal ediliyor: "birbirini kesmemeli, deliğin üstünden geçmemeli".<br>• İkisi de GND olduğu için elektriksel bir risk yok. Ama montajda T17'yi lehimlerken T5'in yalıtımı erir, ya da lehim noktasına sonradan ulaşılamaz.<br>• README 26 tellerin `telkural.py` ile denetlendiğini söylüyor; araç tel–tel kesişmesini kontrol etmiyor gibi görünüyor. | `.kicad_pcb` 35384–35391 (T5), 35408–35415 (T17); vialar 35648 (194; 62), 35496 (200; 64); `06-teller-ustten.pdf` görselinde de kesişme görülüyor. | T17 yalnız yedek; README 62'ye göre T5 ile aynı iki adayı bağlıyor. En basit çözüm **T17'yi ve iki viasını kaldırmak**. Yedek istenirse T5'in aynı yanında, C25-Pad2 izi ile R27 / C24 arasında boşluk ölçülerek yeniden yerleştirin. `telkural.py`'ye tel–tel kesişme ve tel–via kontrolü ekleyin. Sonra DRC'yi yeniden çalıştırın. |
| 2 | KÜÇÜK | **Tel PDF'inde etiketler üst üste biniyor.**<br>• "T6 GÜÇ" (192,27; 29,56) ile "T4 GÜÇ" (193,40; 29,18) arası 1,2 mm; 1,6 mm'lik yazılar neredeyse tamamen çakışıyor. PDF'te "T6 T4 GÜÇ" diye okunuyor.<br>• "T5 GÜÇ" (194,98; 58,95) etiketinin sol ucu C24.1 pedine (190; 57,5) değiyor.<br>• README 5'teki "etiketler parçaların üstüne binmiyor" iddiasıyla çelişiyor. | `.kicad_pcb` 35217, 35228, 35239; `06-teller-ustten.pdf` | T4 etiketini telin doğu ucuna, örneğin ≈(197; 25) civarına taşıyın. T5 etiketini 2 mm doğuya kaydırın. |
| 3 | KÜÇÜK | **Silinen eski viadan artık bakır poligonu kalmış.** Dolu, GND ağlı bir gözyaşı (teardrop) poligonu x 185,85–189,35, y 27,4–29,6 aralığında duruyor; ucu kaldırılmış viaya (189,35; 28,5) bakıyor. GND olduğu ve DRC temiz olduğu için zararsız, ama README 5'teki "artık iz kaldırıldı" iddiası tam doğru değil. | `.kicad_pcb` 34870–34884 (`gr_poly`, B.Cu, GND) | Poligonu silip dolguyu yeniden hesaplayın. |
| 4 | KÜÇÜK | **C25-Pad1 (U2 çıkışı) izinin bir bölümü hâlâ 1,8 mm.** y=12,03'te; kenar boşluğu 1,13 mm. | `.kicad_pcb` 36058–36087 | Kenar payı izin verirse 2 mm'ye çıkarın. |
| 5 | KÜÇÜK | **10 ince GND teli tek başına ve yedeksiz.** | `istatistik.json` 18–223 | Montajdan sonra her telin iki ucunu multimetreyle ölçün. |
| 6 | NOT | **Bazı boşluklar kuralı karşılıyor ama tercih edilen 1 mm'nin altında:**<br>• (194; 62) viası ile C25-Pad2 izi: 0,83 mm<br>• (200; 64) viası ile C25-Pad2 izi: 0,89 mm<br>• DIP-8, TR1 ve LED pedleri arası: 0,80 mm | `.kicad_pcb` 36587, 36651; `pedler.tsv` 60–61, 165–175 | Asitten sonra büyüteçle kontrol edin. #1 için T17 kaldırılırsa (194; 62) noktası da ortadan kalkar. |
| 7 | NOT | **DRC'de README'de gerekçesi olmayan yok sayılmış kontroller var:** `missing_courtyard`, `track_not_centered_on_via`, `footprint_filters_mismatch`, `footprint_type_mismatch`. README yalnız `lib_footprint_mismatch`'i açıklıyor. | `drc.json` 5–30; README 32 | README'ye kısa gerekçe ekleyin. |
| 8 | NOT | **Gürültü ve yerleşim.** Giriş yolu x < 55'te: J1.T (40,75; 103,5) → R5 (42,5–52,66; 87,5) → Q1 (46–49; 66–71). Güç katı ve hoparlör yolu x > 155'te. Aradaki mesafe iyi. C21-Pad1 (114,4 mm) ve C25-Pad2 (102 mm) izleri uzun. | `pedler.tsv` 65, 84–86, 139–140; `ag_iz_genislikleri.tsv` 22, 26 | Bilgi amaçlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını düğüm düğüm kontrol ettim; sapma yok.
  - Brifte istenen U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1 tamamen eşleşiyor.
  - J2.RN boşta (`unconnected-(J2-PadRN)`); MH1–MH5 ağsız.
- **U1 (LM386):** 1 = R8.1, 2 = GND, 3 = Net-(P2) (+IN), 4 = GND, 5 = C14.1 / R9.1 (OUT), 6 = /V2, 7 = C12.1 (BYPASS), 8 = C11.2. Fiziksel dizilim: pin 1 (79,5; 81,5) yuvarlatılmış kare; üstten bakışta saat yönünün tersine sıralı.
- **U2 (TDA2003):** 1 = C22.1 (+IN), 2 = R25.1 / R26.1 (−IN), 3 = GND, 4 = C25.1 / R25.2 / R27.1, 5 = /V12. Pinler x 182,22 → 189,02 sırasında.
- **Q1:** G = 1 (49; 71,5), S = 2 (46,46; 68,96, geriye bükülü orta bacak), D = 3 (49; 66,42). Şemadaki pin numaralarıyla aynı.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'te ped 1 (+) DC olarak yüksek tarafta.
- **Diyotlar:**
  - D1: ped 1 = K = /V12, ped 2 = A = P5.
  - D2: ped 1 = K = GND, ped 2 = A = R3.2.
- **Teller:**
  - 17 tel, 34 via. Bütün uçlar aynı ağdaki bir viaya oturuyor (`.kicad_pcb` 35496–35733, 37178–38055).
  - Uzunluklar README ve `istatistik.json` ile tutarlı (toplam 168 mm, en uzunu 15,8 mm).
  - T9, TB2 gövdesinden geçmiyor: kablo kenarı ile gövde (fab y=112,1) arası en az ≈0,65 mm. D2 ve J2 pedlerinden de uzak.
  - T1 ile T2 kesişmiyor; aralarındaki en dar yer ≈0,8 mm.
  - #1 dışında kesişen tel bulmadım.
- **Halka:** En küçükleri J2 R/RN (0,4 mm), DIP-8 / TR1 / LED (0,47 mm), vialar (0,85 ve 0,95 mm). Hepsi ≥ 0,35 mm.
- **J2 R–RN istisnası:** Pedler 338,96° döndürülmüş. Merkezler arası 2,79 mm, boşluk ≈0,39 mm. `.kicad_dru`'daki 0,3 mm istisnası içinde.
- **Kenar:** GND dolgusu kenardan 1 mm içeride (x ≤ 214, y ≤ 125).
- **Ön panel sırası (kart üstündekiler):** J1 (41) < RV4 (59–69) < RV1 (81–91) < [SW1 için boşluk] < RV2 (124–134) < RV3 (148–158) < J2 (170–180) < D2 (189–191). Güç anahtarı kablo pedli.
- **Lazer dosyası:** `01-...pdf` aynalı (MH4 / MH5 yer değiştirmiş, ölçek yazısı ters), negatif ve 50 mm cetvelli.
- **`.drl` ve DRC aynı kart üzerinde:** `.drl` 18:28:15'te, DRC 18:28:18'de üretilmiş. Yeni delikler `.drl`'de var.
- **DRC / ERC:** Sayımlar yukarıdaki gibi; serigrafi ve `lib_symbol_issues` dışında kayıt yok.

## 5. Doğrulanamayanlar

- **KiCad DRC:** Kendim çalıştıramadım. `drc.json`'a ve elle ölçtüğüm noktalara dayanıyorum.
- **Klemens kablo giriş yönü:** TB1 ve TB2'de kablonun hangi yandan girdiğini ayak izinden kesin çıkaramadım. Giriş güneye bakıyorsa hoparlör kablosu T9'un batı viasının, (190,5; 114,5), üstünden geçebilir.
- **GND adaları:** 13 dolgu poligonunun tamamını izlemedim. T9'un cebe ve doğu adasına oturduğunu poligon noktalarından doğruladım. Öteki adalar için `unconnected_items: []` kaydına güvendim.
- **Lazer PNG:** 1000 dpi görüntüyü piksel düzeyinde incelemedim.
- **Veri sayfaları:** BF245B ve TDA2003'ün fiziksel bacak sırasını doğrulayamadım. README 36'daki uyarı geçerli.
- **Soğutucu ve kutu ölçüleri:** `parca-gorselleri/` klasörde yok.
- **`sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız netlist eşleşmesine ve `schematic_parity: []` kaydına dayanarak söylüyorum.