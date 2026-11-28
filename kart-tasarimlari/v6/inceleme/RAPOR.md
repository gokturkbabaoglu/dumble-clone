# Bağımsız PCB inceleme raporu: kart v6 (12 V gitar amfisi, tek yüz)

## 1. Özet ve karar

- **Şemaya uyum ve pin eşlemesi doğru.** Netlist'teki 50 ağın hepsini `pedler.tsv` ile tek tek karşılaştırdım; her ped doğru ağda. Pin eşlemeleri ve kutuplar da doğru. DRC'de bakır ihlali, bağlantısız eleman ya da şema farkı yok.
- **Önceki raporun güç katı bulguları büyük ölçüde düzeltilmiş.** V12 ve hoparlör sinyal yolunda artık tel yok. U2.3, C7 ve C2 ile aynı bakır adada.
- **İki yeni ÖNEMLİ sorun var:**
  - **4 tel ucu via'da değil, 0,8 mm delikli parça pedinde bitiyor.** Bunlar README'deki ortak delik listesinde yok.
  - **Güç katının GND dönüşü hâlâ telden geçiyor.** TB1.2 ile U2 adası arasında T6, TB2.2 ile TB1.2 arasında T13 var.
- Teller 12'den 17'ye çıkmış (195,9 mm → 205,8 mm).

**Karar: DÜZELTME GEREK.** Kritik bir elektrik hatası bulmadım.

## 2. Düzeltme kontrolü (ONCEKI_RAPOR.md, v5 incelemesi)

| Önceki # | Konu | Durum | Kanıt |
|---|---|---|---|
| 1 | U2.3'ün GND adası yalnız tellerle bağlı | **Kısmen düzeltildi.** 9. dolgu parçası U2.3'ten başlıyor; C24.2, C7.2, C2.2, C23.2 ve R24.2'yi de içine alıyor (sınır noktalarından elle izledim). Ama bu ada TB1.2'nin adasına yalnız T6 teliyle bağlı (bkz. yeni #2). | `.kicad_pcb` 43211–43342 |
| 2 | Hoparlör yolu telde | **Düzeltildi (sinyal tarafı).** C25-Pad1 ağında tel yok, iz 1,8–2,5 mm. C25-Pad2 ağında yalnız T17 var (4 mm). GND dönüşü ise hâlâ telde (yeni #2). | `ag_iz_genislikleri.tsv` 28–30 |
| 3 | V12 dolambaçlı ve ince | **Düzeltildi.** Tamamı 2,0 mm, 127,7 mm, telsiz. D1.K (178; 70,5) → C2.1 → C7.1 → U2.5 kısa. README'nin "besleme hedefi 3,0 mm" ifadesine ise ulaşılmamış. | `ag_iz_genislikleri.tsv` 2; `pedler.tsv` 24, 48, 58, 180 |
| 4 | Kaplamanın en ince yeri 1,0 mm | **Düzeltilmedi.** Hâlâ `min_thickness 1`. | `.kicad_pcb` 40857 |
| 5 | README çelişkileri | **Düzeltilmedi.** 25. satır hâlâ "en ince şerit 1,5 mm" diyor. `amfi_yeni.kicad_pro` (72. satır) ve `inceleme/RAPOR.md` (75. satır) klasörde yok. | `README.md` 25, 72, 75 |
| 6 | Teller çok ve uzun | **Kötüleşti.** 17 tel, 26 düz parça, 205,8 mm, 27 geçiş deliği. | `istatistik.json` 15–17 |
| 7 | D2 ve Q1'de bakırda kutup işareti yok | **Aynı.** D2'nin iki pedi de oval, Q1'in pedleri yuvarlak. | `pedler.tsv` 60–61, 84–86 |
| 8 | M3 pullar GND'ye köprü kurabilir | **Aynı.** MH pedleri Ø6,4 ve ağsız. | `pedler.tsv` 74–78 |
| 9 | Giriş katı ve uzun TDA2003 giriş ağı | **Aynı, ağ uzamış.** C21-Pad1 94,3 mm'den 108,1 mm'ye çıkmış. | `ag_iz_genislikleri.tsv` 24 |
| 10 | DRC'de yok sayılan kontroller | **Aynı.** 210 kaydın hepsi `silk_*`. Yok sayılanlar aynı liste. | `drc.json` 5–30 |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | **ÖNEMLİ** | **4 tel ucu via'da değil, 0,8 mm delikli parça pedinde bitiyor:** T2 → R27.2 (195,84; 64,5); T8 → R30.2 (131,84; 96,5) ve R21.1 (136,5; 90,5); T9 → R1.2 (141,84; 48). Bu noktalarda via yok; deliklerin dördü de matkap dosyasında 0,8 mm takımında (T1). README'deki ortak delik listesinde yalnız R22.2, R29.2 ve R17.2 var (1,2 mm). Direnç bacağı ile zil teli 0,8 mm deliğe birlikte sığmaz. Kullanıcı kuralına göre tel uçları via olmalı. | `.kicad_pcb` 37311, 37463, 37615, 37630; `amfi_yeni.drl` 109, 115, 121, 158 (T1 = 0,8); `pedler.tsv` 88, 114, 126, 134; `README.md` 34–38 | Ya bu 4 pedin deliğini 1,2 mm yapıp README listesine ekleyin, ya da her uca ayrı bir via koyun. |
| 2 | **ÖNEMLİ** | **Güç katının GND dönüşü telden geçiyor.** TB1.2 (197,58; 81,5) 8. adada, U2.3, C7.2 ve C2.2 9. adada, TB2.2 ile D2.1 3. adada. Bu adalar yalnız T6 (8↔9) ve T13 (3↔8) telleriyle birleşiyor. Yani hem besleme dönüşü hem hoparlör dönüşü iki telden geçiyor. T6 kötü lehimlenirse U2'nin GND'si başka adalar ve teller üzerinden dolaşır. README'nin "hoparlör ve güç girişi hatlarında TEL YOK" ifadesi GND tarafı için doğru değil. | Dolgu parçaları: 3. `.kicad_pcb` 42114 (TB2.1 çevresi 42231–42240), 8. 43064 (TB1.1 ve F1 çevresi), 9. 43211; via'lar (184,69; 66,06), (194; 68), (186; 92), (192; 96): 35515, 35539, 35579, 35531 | TB1.2, TB2.2 ve C7.2/U2.3 adası arasında alt yüzde en az 2 mm'lik sürekli bir GND bakır yolu açın. C25-Pad2 izinin x≈202'deki dikey kısmı bu adaları ayırıyor. |
| 3 | KÜÇÜK | **T17 gereksiz ve keskin açılı bir birleşim var.** J2.R'den gelen 1,5 mm iz (172,4; 117,4 → 175,5; 109,5), aynı ağdaki 2,5 mm izi (165; 112 → 178,6; 112) yaklaşık (174,5; 112) noktasında alt yüzde kesiyor. Yani J2.R zaten bakırla J2.T'ye bağlı; T17 ve iki via'sı fazladan. Keskin açılı kesişme asitte tuzak oluşturabilir. | `.kicad_pcb` 35741, 35789, 35829 | T17'yi ve iki via'yı kaldırın, kesişmeyi düzgün bir T birleşimine çevirin. |
| 4 | KÜÇÜK | **RV2.2 → RV3.3 bağlantısı çok uzun.** Pinler arası düz mesafe ~29 mm, ama ağ 104,7 mm bakır + 49,3 mm tel (T1, 4 büküm) ile kurulmuş. Bu yüksek empedanslı bir sinyal ve güç bölgesinin yakınından geçiyor (T1 ucu 151,3; 69,2; P5 159; 79). | `ag_iz_genislikleri.tsv` 52–53; `README.md` 52 | Pot sırasına yakın, ~30 mm'lik kısa bir tel ya da bakır yol kullanın. |
| 5 | KÜÇÜK | **Hoparlör yolunda 1,5 mm'lik bir boğaz var.** C25-Pad2'de (187,68; 95,23) → (183,64; 99,27), ~5,7 mm. R3.2 pedine yaklaşık 0,8 mm. Kural sağlanıyor ama "tercihen ≥2 mm" değil. | `.kicad_pcb` 35861–35866 | R3'ü biraz kaydırıp izi 2,5 mm yapın. |
| 6 | KÜÇÜK | **Soğutucu alanı R25.2 ile çakışıyor olabilir.** U2 ayak izindeki Dwgs.User dikdörtgeni kartta x 174,6–196,6, y 21,98–35,98'e denk geliyor. R25.2 pedi (176,16; 33,5) bu alanın içinde ve U2 çıkış ağında. TDA2003'ün tırnağı GND; soğutucu bacağa değerse çıkış GND'ye kısa devre olur. Soğutucu kart kenarından 8 mm dışarı taşıyor; U2 gövdesi kenara 0,67 mm. | Ayak izi dosyası 216–225; `.kicad_pcb` 26695; `pedler.tsv` 122 | R25'i sola kaydırın ya da soğutucu ölçüsünü doğrulayın. |
| 7 | KÜÇÜK | **README dosyalarla çelişiyor:** (a) 25. satır "en ince şerit 1,5 mm", dosyada `min_thickness 1`; (b) 5. satır "GND telleri ~86 mm", gerçekte 93,4 mm; (c) ortak delik listesi eksik (#1); (d) `amfi_yeni.kicad_pro` ve `inceleme/RAPOR.md` klasörde yok. | `README.md` 5, 25, 34–38, 72, 75; `ag_iz_genislikleri.tsv` 7; `.kicad_pcb` 40857 | README'yi güncelleyin. |
| 8 | KÜÇÜK | **Teller çoğaldı:** 17 tel, 205,8 mm; bunların 9'u GND teli (93,4 mm). Kullanıcının "az ve kısa" kuralına ters yönde. | `istatistik.json`; `README.md` 50–68 | #2 düzeltilirse T6, T13 ve T7 gereksizleşebilir. |
| 9 | NOT | **Güç anahtarı pedleri kartın içinde.** P4 (171,5; 92) ve P5 (159; 79), J2 ve D2'nin solunda kalıyor. Anahtar kabloyla bağlandığı için panel sırası bozulmuyor, ama kablo ~40–50 mm uzar. | `pedler.tsv` 82–83 | Bilgi amaçlı. |
| 10 | NOT | **Giriş katı güç katından uzak.** J1 → R5 → Q1 x ≈ 40–55'te, güç katı x > 155'te. TDA2003 giriş ağı (C21-Pad1) ise 108,1 mm ve kartı çapraz geçiyor. | `ag_iz_genislikleri.tsv` 24, 34, 43 | Uğultu olursa önce #2'yi düzeltin. |
| 11 | NOT | D2 ve Q1'de bakırda kutup işareti yok; MH pedleri ağsız ve Ø6,4. | `pedler.tsv` 60–61, 74–78, 84–86 | Montajda yerleşim PDF'ini kullanın; Ø7 pul seçin. |

## 4. Doğru bulunanlar

- **Netlist ↔ ped:** 50 ağın tamamını karşılaştırdım (`netlist.net` 5313–6478 ile `pedler.tsv`); her ped doğru ağda. GND'de 36 düğüm var, `pedler.tsv`'de de 36 GND pedi. J2.RN boşta. İstenen parçaların hepsi tümüyle kontrol edildi: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1.
- **LM386:** 1 = R8.1, 2 = GND, 3 = P2/R7/RV1.2, 4 = GND, 5 = C14+/R9.1, 6 = /V2, 7 = C12+, 8 = C11.2. DIP sırası doğru, ped 1 yuvarlatılmış kare.
- **TDA2003:** 1 = C22+, 2 = R25.1/R26.1, 3 = GND, 4 = C25+/R25.2/R27.1, 5 = /V12. Aynı sıradaki pedler arası boşluk 1,0 mm, çaprazda ~1,14 mm.
- **Q1:** Şemada G_1, S_2, D_3; ayak izinde aynı ped numaraları. S pedi (2,54; −2,54) kadar geride. Pedler arası boşluk 1,09 mm.
- **Elektrolitikler:** C1, C3, C5, C7, C8, C9, C12, C14, C22, C23 ve C25'te + ucu (ped 1) DC olarak yüksek tarafta. Küçük elektrolitlerde bacak aralığı 3,5 mm (ayak izi dosyası 1320–1336).
- **Diyotlar:** D1'de K (ped 1, kare) = /V12, A = P5. D2'de ped 1 = K → GND, ped 2 = A → R3.2.
- **Besleme sırası:** TB1.1 → F1 → P4 … P5 → D1.A, 3,0 mm iz.
- **Teller:** 27 via'nın her biri, bağlı olduğu telle aynı ağda. Tellerin hiçbiri kesişmiyor. Gövde ve ped mesafelerini elle hesapladım; hiçbiri bir gövdenin ya da başka bir pedin üstünden geçmiyor:
  - T4, D1 gövdesinden ≥1,6 mm, D1.2 pedinden 0,9 mm uzakta.
  - T6, C2 gövdesinden ~1,2 mm uzakta.
  - T17'nin via'ları J2 gövdesinden ~1 mm uzakta.
  - T1, R18, R12, R19 ve C21'den ≥3 mm uzakta.
- **Kenar, halka, boşluk:**
  - Kenar ≥1 mm; tek istisna J2.S (0,2 mm), kurala uygun.
  - En dar halka 0,40 mm (J2 R/RN).
  - Pedler arası en küçük boşluk 0,8 mm (U1, TR1, D2).
- **DRC ve ERC:** DRC'de `unconnected_items` ve `schematic_parity` boş; 210 kaydın hepsi serigrafi. ERC'deki 122 kaydın hepsi `lib_*` türünde.
- **Ön panel sırası:** J1 → RV4 → RV1 → (SW1 kablo) → RV2 → RV3 → J2 → D2 (`pedler.tsv`'deki x değerleri).
- **Lazer PNG:** Aynalı (MH3 ve MH5 konumlarıyla doğruladım, yazı ters okunuyor) ve negatif; kenarda siyah bant var; 50 mm cetvel var; A4 / 1000 dpi.

## 5. Doğrulanamayanlar

- **GND adalarının tamamı:** Yalnız 3., 8. ve 9. dolgu parçasının sınırlarını izledim. C1.2'nin ve diğer 6 adanın hangi telle hangi adaya bağlandığını çıkaramadım.
- **`parca-gorselleri/`:** Klasörde yok. Soğutucu ölçüsü (#6), jak ve anahtar ölçüleri, TB1/TB2'nin kablo giriş yönü kontrol edilemedi.
- **BF245B'nin gerçek bacak sırası:** Veri sayfası klasörde yok; README'deki montaj uyarısı mevcut.
- **C11'in kutbu:** İki ucu da LM386'nın kazanç pinlerine (1 ve 8) gidiyor ve DC seviyeleri birbirine yakın. Kutbun önemi olmadığını düşünüyorum ama doğrulayamadım.
- **PDF'ler ve `sema.pdf`:** Açmadım. Şemanın değişmediğini yalnız `schematic_parity: []` ve netlist eşleşmesiyle doğruladım.