# Bağımsız PCB inceleme raporu: kart v10

## 1. Özet ve karar

- **Kart şemaya uyuyor.** `netlist.net` içindeki 50 ağın her düğümünü `pedler.tsv` ile tek tek karşılaştırdım; hepsi doğru ağda. LM386 ve TDA2003 pinleri, Q1, elektrolitiklerin kutupları, D1 ve D2 yönü doğru.
- **v9 raporundaki bulgular düzeltilmiş.** Üç güç viasının boşluk sorunu giderilmiş. `.kicad_dru` artık geçersiz kural içermiyor. Elle yaptığım ölçümlerde 0,8 mm'nin altında bakır–bakır boşluk bulmadım; en dar yer 0,83 mm.
- **Yeni bir önemli bulgu var.** Hoparlör dönüşünün (TB2.2) GND bakırı, kartın geri kalanına yalnız **D2 LED anot pedi ile kart kenarı arasındaki 1,6 mm'lik bir boğazdan** bağlanıyor. Bütün hoparlör akımı bu tek noktadan geçiyor.
- DRC: 207 kaydın hepsi serigrafi uyarısı. Bağlantısız öğe yok, şema eşliği temiz. ERC: 122 kaydın hepsi `lib_symbol_issues`.

**Karar: DÜZELTME GEREK.** Tek ve küçük bir düzeltme yeterli: TB2.2 cebine kısa bir GND teli eklemek (bulgu #1).

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v9)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | Üç güç viası 0,8 mm kuralını ihlal ediyordu | **Düzeltildi** | • (189,35; 28,5) viası kaldırılmış. Yerine T4 (188,35; 23,5): V12 dikey izine 1,52 mm, U2.5 pedine 1,47 mm.<br>• (194; 62) artık Ø2,6: C25-Pad2 izine **0,83 mm**.<br>• (200; 64) Ø2,6: aynı ize **0,89 mm**.<br>Vialar: `.kicad_pcb` 35557, 35629, 35477. C25-Pad2 izi: 36560. |
| 2 | `drc.json` kartla çelişiyordu | **Düzeltildi** (KiCad'i kendim çalıştırmadım) | • `.kicad_dru` 1–22'de "Termal kol" kuralı yok.<br>• `.drl` 18:12:01'de, DRC 18:12:04'te üretilmiş; ikisi aynı kart üzerinde.<br>• Kuralların gerçekten uygulandığına iki kanıt: README "0,8'i mikronla kaçıran 3 iz 1,98 mm'ye inceltildi" diyor, ve 1,98 mm izler var (`.kicad_pcb` 37040).<br>• Elle ölçtüğüm noktaların hiçbirinde 0,8 mm altı boşluk yok. |
| 3 | (194; 59) ile (194; 62) güç viaları üst üste biniyordu | **Düzeltildi** | (194; 59) viası artık yok (via listesi 35477–35698). |
| 4 | README tutarsızlıkları | **Düzeltildi** (küçük bir artık var, bulgu #5) | README 15 artık Ø3,2 / 1,3 güç deliklerini anıyor. README 42: "teller düz (büküm yok)". |
| 5 | Tel PDF'inde etiket yoktu | **Düzeltildi** | `06-teller-ustten.pdf`: T1–T16 yazılı; T4, T5, T6 "GÜÇ" etiketli. |
| 6 | C25-Pad1 izi 1,8 mm | **Aynı** | `.kicad_pcb` 36032, 36056 (genişlik 1.8) |
| 7 | Öteki GND bağlantıları tek tel | **Aynı** | `istatistik.json` 18–186 |
| 8 | Gürültü: uzun C21-Pad1 ve C25-Pad2 izleri | **Aynı** | `ag_iz_genislikleri.tsv` 22 (114,4 mm), 26 (102,0 mm) |
| 9 | DIP-8, 3296W ve LED pedleri arası tam 0,8 mm | **Aynı** (bilinçli) | `pedler.tsv` 60–61, 165–175; README 38 |
| — | Soğutucu kenardan taşıyor olabilir | **Doğrulanamadı** | `parca-gorselleri/` hâlâ klasörde yok (Glob listesi), BRIF ise var diyor. U2 gövde keepout'u y=10,428'de, kart kenarı y=10'da (`.kicad_pcb` 40133). |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **Hoparlör GND dönüşü tek ve dar bir boğaza bağlı.** TB2.2 ve D2.K'nin bulunduğu GND cebi kuzeyde, batıda ve doğuda kapalı:<br>• Kuzeyde R3.2 pedi ile D2-A diyagonali var. R3.2 ile C25-Pad2 izi arası 1,41 mm; dolgu bu aralıktan geçemiyor (0,8 + 1,5 + 0,8 = 3,1 mm gerekir).<br>• Batıda TB2.1 pedi, TB2-Pin1 izi ve J2.TN / J2.S pedleri var.<br>• Doğuda x=194,88'deki D2-A dikey izi var.<br>Cebin büyük doğu adasına tek bağlantısı güney kenarda. D2.A pedinin altında bakır y 123,40–125,0 arasında, yani **1,6 mm**. D2-A iz ucunun altında 2,2 mm.<br>Sonuç: hoparlör akımının tamamı (≈1,2–1,4 A tepe) kart kenarındaki, LED lehiminin hemen yanındaki bu boğazdan geçiyor. Alt sınır olan 1,5 mm'yi karşılıyor ama tercih edilen 2 mm'nin altında. Boğaz koparsa hoparlörün "−" ucu boşta kalır.<br>v9 raporunda "Ada E"ye doğrudan tel iniyordu. v10'da T5 ve T16'nın doğu uçları, (199; 69) ve (200; 64), bu cebin dışında, doğu adasında. | GND dolgu poligonu: `.kicad_pcb` 41620–41822.<br>• Boğaz: 41733–41734 (D2.A çevresinde y=123,4005) ve 41676–41677 (alt kenar y=125).<br>• TB2.1 çevresi: 41694–41704.<br>• R3.2 / C25-Pad2 sıkışması: 41706–41709 ve 41763–41767.<br>İzler: D2-A 37024 (genişlik 1,5), 37040 (1,98), 37064; C25-Pad2 36528; TB2-Pin1 37464.<br>Pedler: `pedler.tsv` 60–61, 132, 163–164. | Cepten doğu adasına kısa bir GND teli ekleyin. Örnek: (190,8; 114) → (199; 114), Ø3,2 / 1,3 delik, ≈8 mm, ≥0,5 mm² kablo. Tel D2-A izinin üstünden geçer; bu sorun değil, çünkü iz alt yüzde.<br>Alternatif: T16'nın bir ucunu cebe taşıyın. Değişiklikten sonra DRC'yi yeniden çalıştırın. |
| 2 | KÜÇÜK | **C25-Pad1 (U2 çıkışı) izinin bir bölümü 1,8 mm.** U2.4 → R25 kolu. Önceki #6, değişmedi. | `.kicad_pcb` 36032, 36056 | U2 pin dizisinden çıktıktan sonra 2 mm'ye çıkarın. |
| 3 | KÜÇÜK | **Öteki GND bağlantıları tek tel.** 10 GND teli tek başına, 1,0 mm, yedeksiz: T2, T3, T7–T13, T15. Önceki #7. | `istatistik.json` 18–186; README 46–61 | Montajdan sonra her telin iki ucunu multimetreyle ölçün. |
| 4 | KÜÇÜK | **T5 güç teli TB1 gövdesine çok yakın geçiyor.** TB1 keepout köşesine (192,97; 65,95) olan mesafe 0,16 mm; fab çizgisine ≈0,5 mm. Çizimde tel 1,6 mm, ama yalıtımlı 0,5 mm² kablonun dış çapı 2,1 mm ve üstü; kablo klemens gövdesine yaslanır. Elektriksel risk yok (gövde plastik). | Tel: `.kicad_pcb` 35381–35388. TB1 keepout: 39947. | İsterseniz (199; 69) ucunu 1 mm kuzeye alın. |
| 5 | KÜÇÜK | **README ve tel PDF'inde küçük artıklar.**<br>• README 61: T16 "ZORUNLU" olarak etiketli. Gerçekte T5'in yedeği (README 5: "1 kalın + 1 ince yedek").<br>• PDF'te "T6 GÜÇ" etiketi C2 çiziminin üstüne binmiş.<br>• `.kicad_pcb`'de, eski via konumunda (189,35; 28,5) biten artık bir GND izi duruyor. Ada içinde kaldığı için zararsız. | README 49–61; `06-teller-ustten.pdf`; `.kicad_pcb` 35217 (etiket), 35734–35741 (artık iz) | Metni ve etiketi düzeltin, artık izi silin. |
| 6 | NOT | **Bazı boşluklar kuralı karşılıyor ama tercih değerinin (1 mm) altında:**<br>• (194; 62) viası ile C25-Pad2 izi: 0,83 mm<br>• (142,3; 60,14) viası ile R18.1 pedi: 0,92 mm<br>• (200; 64) viası ile C25-Pad2 izi: 0,89 mm<br>• DIP-8, TR1 ve LED pedleri arası: 0,80 mm | `.kicad_pcb` 35629, 35589, 35477; `pedler.tsv` 105, 60–61, 165–175 | Asitten sonra büyüteçle kontrol edin. |
| 7 | NOT | **Gürültü ve yerleşim.** Giriş yolu (J1.T (40,75; 103,5) → R5 → Q1 (46–49; 66–71)) x < 55'te. Güç katı ve hoparlör yolu x > 155'te. Aradaki mesafe iyi. C21-Pad1 (114,4 mm) ve C25-Pad2 (102 mm) uzun. | `pedler.tsv` 65, 84–86, 139–140; `ag_iz_genislikleri.tsv` 22, 26 | Bilgi amaçlı. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını düğüm düğüm kontrol ettim.
  - GND'de 36 düğüm var, `pedler.tsv`'de de 36 GND pedi. V12'de 8, V2'de 6, V3'te 3 düğüm.
  - J2.RN boşta; MH1–MH5 ağsız.
  - Brifte istenen U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1 tamamen eşleşiyor.
- **U1 (LM386):** 1 = R8.1, 2 = GND, 3 = Net-(P2) (+IN), 4 = GND, 5 = C14.1 / R9.1 (OUT), 6 = /V2, 7 = C12.1 (BYPASS), 8 = C11.2.
- **U2 (TDA2003):** 1 = C22.1 (+IN), 2 = R25.1 / R26.1 (−IN), 3 = GND, 4 = C25.1 / R25.2 / R27.1, 5 = /V12.
- **Q1:** Şemada G = 1, S = 2, D = 3; ayak izinde aynı numaralar. S ortadaki geriye bükülü bacak, konumu (46,46; 68,96). Kartta G, S ve D yazıları var (`.kicad_pcb` 31611–31635).
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23 ve C25'te ped 1 (yuvarlatılmış kare, +) DC olarak yüksek tarafta.
- **Diyotlar:**
  - D1: ped 1 = K = /V12, ped 2 = A = P5.
  - D2: ped 1 = K = GND (solda), ped 2 = A = R3.2.
- **Teller (16 tel):**
  - 32 ucun hepsi aynı ağda bir viaya oturuyor.
  - Hepsi tek düz parça; en uzunu 15,8 mm.
  - Kesişen tel yok.
  - Güç telleri T4, T5 ve T6'yı C2, C25, TB1 ve U2 gövde keepout'larına ve yakın pedlere karşı ayrıca ölçtüm; hiçbiri gövdenin ya da pedin üstünden geçmiyor.
  - T4 ve T6, U2 adasını V12'nin doğusundaki adaya bağlıyor (2 kalın tel). T5 ve T16 o adayı hoparlör tarafının doğu adasına bağlıyor.
- **Akım ve iz genişliği:**
  - TB1 → F1 → P4 ve P5 → D1.A izleri 3,0 mm.
  - V12 tamamen 2,0 mm.
  - TB2.1 → J2.TN 3,0 mm.
  - C25-Pad2 izi 2,0 mm.
  - U2.3 GND saplaması 2 mm; U2.1 ve U2.5 pedlerine 1,2 mm boşluk.
- **Kenar:** Kart 30–215 × 10–126 mm, GND dolgusu kenardan 1 mm içeride. J2.S kenara 0,2 mm; bu, brifteki jak istisnasının kapsamında.
- **Lazer dosyası:** Görüntü aynalı. MH4 ve MH5'in yer değiştirmesinden ve ters yazılmış ölçek metninden doğruladım. 50 mm cetvel mevcut.
- **`.drl`:** Delik çapları kartla tutarlı. Güç viaları 1,3 mm, öteki vialar 0,9 mm.
- **DRC / ERC:** DRC'de serigrafi dışında kayıt yok; ERC'de yalnız `lib_symbol_issues` var.

## 5. Doğrulanamayanlar

- **KiCad DRC:** Kendim çalıştıramadım. `.kicad_dru` koşullarının (`A.Parent`, `A.Pad_Number`, `intersectsCourtyard`) KiCad 10'da geçerli olduğunu dolaylı kanıtlara dayanarak kabul ettim.
- **GND adaları:** 13 dolgu poligonunun tamamını izlemedim. Doğu adasını (41620) noktalardan izledim; U2 adası ile V12 doğusundaki adanın ayrımını iz geometrisinden çıkardım. Öteki adaların bağlantısı için `unconnected_items: []` kaydına güvendim.
- **Lazer PNG:** 1000 dpi görüntüyü piksel düzeyinde, özellikle bulgu #1'deki boğazda incelemedim.
- **Veri sayfaları:** BF245B ve TDA2003'ün fiziksel bacak sırasını doğrulayamadım; veri sayfası klasörde yok. Bu konuda README 36'daki uyarı geçerli.
- **Soğutucu ve kutu ölçüleri:** `parca-gorselleri/` klasörde yok.
- **`sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız netlist eşleşmesine ve `schematic_parity: []` kaydına dayanarak söylüyorum.