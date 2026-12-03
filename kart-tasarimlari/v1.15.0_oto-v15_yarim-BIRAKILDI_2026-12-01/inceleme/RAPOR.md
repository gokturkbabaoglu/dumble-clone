# v15 Bağımsız İnceleme Raporu (elle yerleşim adayı)

## 0. Asıl soru: **BIRAK, v12-final'e dön**

**Gerekçe:**
- Açıkların çoğu birkaç telle kapanmıyor, yerleşimin yapısından kaynaklanıyor. Kartın sağ üçte birinde üç yol birbirini kesmek zorunda:
  - **Güç yolu:** TB1 (arka) → F1 → ön paneldeki güç anahtarı → D1 → tekrar arkaya, U2 ve C1/C7'ye.
  - **Hoparlör yolu:** C25 → ön paneldeki J2 → TN → tekrar arkaya, TB2'ye.
  - **Ses yolu:** ön paneldeki VOL sileceği (RV3.2) → arkadaki TDA girişi (R23).
- U2'nin çıkış izi (U2.4) U2.5'in üstünden dolanıyor: (180.6,41)→(187.16,47.01)→(187.16,54). Bu yüzden U2.5 (V12) ve U2.2 (geri besleme) kutuya kapanmış durumda.
- LM386'nın besleme ucu U1.6 da kutulanmış. 2,54 mm aralıkta yan yana iki 2,0 mm iz ucu arasında 0,54 mm kalıyor (en az 0,8 gerekli). Soket pimi deliği doldurduğu için o deliğe tel de girmez.
- 11 açığın 3'ü kolay ya da tek telle kapanır, 1'i (GND adası) şartlı olarak tek telle kapanır, 7'si yapısal.
- Tahmini ek iş: 8–13 tel, bunların 3–6'sı güç ya da hoparlör akımı taşıyan ağlarda, artı U2, TB1, F1, C25, U1 çevresinde yerleşim değişikliği. Sonuç v12-final'in 17 telinden kötü olur. Ses açısından da daha kötü: VOL sileceği → TDA girişi yolu yaklaşık 60 mm boyunca güç ve hoparlör bölgesinden geçer.
- Sol üçte iki (giriş, LM386, ton yığını) büyük ölçüde iyi. 88,5 mm yükseklik şartsa tek makul yol şudur: sağ bloğu baştan yerleştirmek (aşağıda) ve U1 çevresini yeniden dağıtmak (bkz. #2). Bu da KOŞULLU DEVAM anlamına gelir, ama iş yükü v12-final'e dönmekten büyük.

**Açık bağlantı başına tahmin** (geometri elle hesaplandı, KiCad'de denenmedi):

| # | Açık bağlantı (drc.json) | Kapanır mı? | Nasıl | Ek tel |
|---|---|---|---|---|
| 1 | GND adası: RV3.1 cebi (dolgu poligonu x 134,7–155,2, y 109,7–125; pcb satır 37961) | Şartlı | Cep W9 teli (y=112), RV2-Pad2 alt izi (155.5,112)→(158,121) ve direnç sırası ile kapalı. (152.5,114.6)–(159.5,114.6) arasında ~7 mm yatay tel sığar (RV2 via'sına 0,8, RV3 gövdesine 0,25 mm). Ama aynı koridor #11 için de gerekli, ikisi birden sığmaz | 1 (sağdaki bölgenin ana GND olduğu doğrulanmalı) |
| 2 | /V2 → U1.6 | Mevcut dağılımla hayır | Üst uç U1.7 baypas izinin (76.42, 70.78) yanında, aralık 0,54 mm. İç kanal U1.1 izi (73.88,77.4) ve U1.5 izi (81.5,74.98)→(88.25,72.38) ile dolu. Çözüm: U1.1 dış uçtan çıksın, U1.7 iç uçtan girsin, C12 taşınsın; sonra V2 dikey x≈79'dan C4.1'e inebilir | 0 tel; 2–3 iz + 1 parça kaydırma |
| 3 | /V12 ana grup (C1/C7/C2/C6/R1) ↔ U2.5 | Hayır | U2.5'in tek çıkışı R25 altındaki cep. Oradan C25.1 ile U2-- izi arası ~3,3 mm, 2,5 mm iz için 4,1 gerekli. Üstteki y≈40 koridorunu U2.4 izi kesiyor | 1–2 güç teli + U2 çıkış kaçışının yeniden yapılması |
| 4 | /V12 D1.K–R3 ↔ U2.5 | Hayır | D1.K (176.5,107.5) ile U2.5 arası 60 mm dikey. F1.1 ile C25-Pad2 izi (x=184.94) arası 2,69 mm. TB1→F1 yoluyla topolojik olarak kesişiyor | 2–3 güç teli ya da F1/D1 yer değiştirme |
| 5 | U2-- (U2.2 ↔ R25.1) | Hayır | U2.2 arka sırada. Sağda U2.4 izi, solda U2.1 + U2-+ izi var. TB1.2 ile U2.1 arası 2,62 mm (3,6 gerekli). U2 gövdesi/soğutucusu üstünden tel geçemez. U2-+ ile kesişme kaçınılmaz | TB1/U2 kaydırma + 1 tel |
| 6 | C25-Pad2: J2.T ↔ J2.R | Evet | Alt yüzde düz 2,5 mm iz (179.6,113)→(172.4,117.4). Hesapta engel yok | 0 |
| 7 | Q1-D ↔ C10.1 | Evet, sıkışık | Q1-S (x=63) ve C9-Pad2 (x=65,85→69) izleri panele kadar duvar oluşturuyor. y≈100,5'te (57→78) ~21 mm yatay tel gerekir. TR1 gövdesine ~0,35, C10 gövdesine ~0,05 mm kalıyor; C10 0,5–1 mm kaydırılmalı | 1 |
| 8 | J2.S ↔ R29.1 | Evet | Alt yüz: R29.1 → (166.5,111) → (166.5,123.8) → J2.S. RN'ye 1,1 mm, kenara 1,2 mm | 0 |
| 9 | TB1.1 ↔ F1.1 | Hayır | TB1.1 şunlarla çevrili: C21-Pad1 zinciri (C22.2→R24.1→C21.1→R23.2), U2-+ izi, C18-Pad1 izi (y=71.09). 40 mm dikey mesafe, F1 gövdesi yasak bölge | 2 güç teli ya da F1'i TB1 yanına taşıma |
| 10 | J2.TN ↔ TB2.1 (hoparlör) | Kısmen | Via (183,115) → tel (193,115), D2-A izinin üstünden geçer. Sonra alt yüzde sağ kenar boyunca (x≈212→205) ~85 mm 2,5 mm iz. TB2 180° çevrilmezse TB2.2 adalanır | 1 tel + uzun iz + TB2'yi çevirme |
| 11 | RV3.2 ↔ R23.1 (VOL sileceği → TDA) | Makul değil | RV3.2, #1 ile aynı kapalı cepte. ~60 mm boyunca J2S, V12, TB1-F1 ve C21 zincirini keser | 2–3 tel; yüksek parazit riski |

## 1. Özet ve genel karar: **KRİTİK**

- DRC'de bakır boşluk, genişlik veya kenar ihlali yok. Yalnız serigrafi uyarıları ve tasarımcının beyan ettiği **11 açık bağlantı** var; 9 tel beyanı da doğru (istatistik.json).
- Açıklar devreyi tamamen çalışmaz kılıyor:
  - Besleme sigortaya ulaşmıyor (TB1↔F1).
  - D1 çıkışı yalnız LED'e gidiyor.
  - LM386 beslemesiz, TDA2003 geri beslemesiz.
  - Hoparlör, ses kontrolü ve ön kat → LM386 bağlantısı kopuk.
- Bunun dışında kural ihlalleri: U1.8'e yandan giren iz ve 1,6 mm boğum. Ana GND dönüşü 1 mm tellerle parçalı. TDA2003'ün yerel dekuplajı yok.

## 2. Düzeltme kontrolü

ONCEKI_RAPOR.md bu klasörde yok, bu yüzden A ve C bölümleri yapılamadı.

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | KRİTİK | V12 üç parçaya bölünmüş. D1 katodu yalnız R3'e bağlı; U2.5 tek başına; C1/C7/C2/C6/R1 grubu ayrı. Hiçbir katta besleme yok | drc.json açık #3–4; tek sağ V12 izi (180,102)→(176.5,107.5) (pcb 33236) | Sağ bloğu yeniden yerleştirin (#0, 3–4) |
| 2 | KRİTİK | TB1.1–F1.1 açık, giriş gücü sigortaya ulaşmıyor | drc.json açık #9 | F1'i TB1 yanına alın ya da güç teli |
| 3 | KRİTİK | U1.6 (LM386 VS) hiç bağlı değil ve geometri gereği kutulanmış | drc.json açık #2; pcb 34020 (baypas), 33388 (U1.5), 34100 (U1.1) | U1 pin dağılımını değiştirin, C12'yi taşıyın |
| 4 | KRİTİK | U2.2 (−IN) açık, TDA2003 geri beslemesiz (açık çevrim, salınım ya da doyum) | drc.json açık #5; U2.4 izi pcb 33300–33330 | U2 çıkış kaçışını değiştirin; R25/R26'yı U2'nin soluna alın |
| 5 | KRİTİK | Hoparlör yolu J2.TN–TB2.1 açık; J2.R ve J2.S de açık | drc.json açık #6, #8, #10 | #6 ve #8 alt yüzden kapanır; #10 için tel + TB2'yi çevirme |
| 6 | KRİTİK | VOL sileceği R23'e bağlı değil. RV3.1 (GND ucu) GND adasında, ses kontrolü çalışmaz | drc.json açık #1, #11; ada poligonu pcb 37961 (RV3.2 deliği r≈2,8) | RV2→RV3 yolunu (W9 + diyagonal) yeniden düzenleyin |
| 7 | KRİTİK | Q1-D–C10.1 açık, ön kat sinyali LM386'ya gitmiyor | drc.json açık #7 | ~21 mm tel + C10'u kaydırma |
| 8 | ÖNEMLİ | U1.8'e iz 45° ile yandan giriyor (uzun uçtan değil) ve sonunda 1,6 mm genişlikte boğum var | pcb 33348–33371; istatistik.json `dar_iz` | İz uzun uçtan, sabit 2,0 mm girsin |
| 9 | ÖNEMLİ | TDA2003'ün yerel dekuplajı yok. Şemada U2 yanındaki C6 (100 nF) ve C7 (1000 µF) kartta U2.5'e ~55–65 mm uzakta | C6 (120.5,41.25), C7 (130,47), U2.5 (182.3,47.7); şema konumları erc.json | 100 nF'yi U2.5'e ≤10 mm yerleştirin |
| 10 | ÖNEMLİ | Ana GND dönüşü parçalı: 9 dolgu poligonu 7 adet 1,0 mm üst telle birleşiyor. U2.3 bölgesi (poligon başlangıcı 179.1,45.97) ile TB2.2 bölgesi arası W6 teli (184→196, y=57,5). Hoparlör dönüş akımı ince telden geçiyor | pcb 32972, 38371, 38024 | Kalın güç teli ya da kesintisiz kaplama (≥2,5 mm) |
| 11 | ÖNEMLİ | Gürültü: VOL sileceği → TDA girişi zorunlu olarak güç/hoparlör bölgesinden geçiyor. Hoparlör gidişi (C25→J2→TB2) ile dönüşü (TB2.2→kaplama) yan yana değil, döngü çok büyük. Hoparlör sıcak izi F1 pedleri arasından geçiyor (x=184,94) | pcb 33484–33522 | Sağ bloğu yeniden yerleştirin; R23'ü RV3 yanına alın |
| 12 | KÜÇÜK | C14-Pad1'de birebir aynı segmentler var (iki çift) | pcb 33388/33404, 33396/33420 | Temizleyin |
| 13 | KÜÇÜK | TB2 pin yönü: TN izi sağ kenardan gelirse TB2.2'yi adalar | TB2.1 (198.5,46.5), TB2.2 (203.58,46.5) | TB2'yi 180° çevirin |
| 14 | NOT | BF245B bacak sırası: ayak izinde ped1 = G (Q_NJFET_GSD). NXP BF245 bilinen sırası 1 = D, 2 = S, 3 = G. Bu doğruysa G ile D yer değiştirir | pedler.tsv Q1; ayak izi açıklaması | Elinizdeki datasheet ile doğrulayın; gerekirse ters takın ya da serigrafiye not düşün |
| 15 | NOT | JP1'in kaldırılması: fiş takılı değilken T, TN üzerinden GND'ye kısa devre olur ve kapı R5 (33k) üzerinden GND'de kalır; boştaki uğultu azalır, zararsız. Risk: jak anahtarı kirlenir ya da aşınırsa fiş takılıyken sinyal zayıflayabilir ve artık devre dışı bırakılamaz. Anahtar ölçülmüş olduğu için kabul edilebilir | netlist: J1.TN, GND ağında | — |
| 16 | NOT | Geri besleme istisnası (U2.4→R25 2,0 mm): kartta bu kol C25-Pad1 ağında zaten 2,5 mm. R25 akımı yaklaşık Vout/222, <30 mA, yani istisna makul | pcb 33292–33330 | — |
| 17 | NOT | 210 serigrafi uyarısı; ev baskısında önemsiz | drc.json | — |

## 4. Doğru bulunanlar

- **Netlist ↔ pedler eşleşiyor.** Tümüyle kontrol edilenler: U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1, P4, P5. Örneklemle kontrol edilenler: C3, C4, C5, C8, C9, C10, C11, C12, C14, R1, R2, R4, R5, R6, R23–R29. DRC `schematic_parity` boş.
- **Pin eşlemesi doğru.** LM386: 1/8 kazanç (C11+R8), 2 ve 4 GND, 3 +IN (RV1 sileceği), 5 OUT, 6 V2, 7 baypas. DIP numaralanması saat yönünün tersine. TDA2003: 1 +, 2 −, 3 GND, 4 OUT, 5 V12.
- **Kutuplar doğru.** D1 katodu V12'de; D2 katodu GND'de. Elektrolitiklerin + uçları doğru: C1, C3, C5, C7, C8, C9, C11, C12, C14, C25.
- **9 tel kurallara uyuyor.** Hepsi yatay ya da dikey, hepsi ≤25 mm (en uzunu W9, 24 mm). Her iki uç aynı ağın via'sı. Gövdelere değmiyor; en dar paylar ~0,35 mm (W2/RV4, W4/R1–R11, W8/RV1). Birbirini kesen yok.
- **İz genişlikleri doğru.** B.Cu izleri 2,0/2,5 mm. Güç ağları (V12, V2, V3, P4, D1-A, C25-Pad1/2) 2,5 mm. Tek istisna #8.
- **Oval ped girişleri** U1.1, U1.3, U1.5, U1.7, TR1.1 ve D2.2'de uzun uçtan (iz ucu ped ucunun 0,2 mm içinde). Komşu pede uzaklık yaklaşık 0,81 mm.
- **GND kaplama ayarları kurala uygun:** en dar şerit 1,5 mm, boşluk 0,8 mm, pedler katı bağlı.
- **Halkalar yeterli:** en küçüğü 0,4 mm (U1, TR1, D2 ovalleri, J2 RN). U2'de çapraz komşu pedler arası 0,76 mm (≥0,7 istisnası içinde).
- **ERC:** yalnız kütüphane yolu uyarıları var, elektriksel hata yok.
- **Ön panel sırası doğru:** J1, RV4, RV1, SW1, RV2, RV3, J2, D2, güç anahtarı. Kart 186,5 × 88,5 mm.
- **Giriş yolu iyi:** J1→R5 11 mm, R5→Q1 12 mm; güç bloğuna 100 mm'den fazla uzakta.

## 5. Doğrulanamayanlar

- README.md, ONCEKI_RAPOR.md, `ev-baskisi/`, `parca-gorselleri/` ve `onizleme.png` klasörde yok. Bu yüzden şunlar yapılamadı: A ve C bölümleri; jak, anahtar ve soğutucu ölçülerinin kontrolü; lazer dosyalarının kontrolü.
- BF245B'nin fiziksel bacak sırası (datasheet klasörde yok).
- 9 dolgu poligonunun tam bağlantı topolojisi. Ada RV3.1 cebi olarak tespit edildi (kanıtlı). Ana GND yolunun hangi tellerden geçtiği kısmen çıkarım.
- Tablodaki kapanma tahminleri elle yapılan boşluk hesabına dayanıyor; KiCad'de denenmedi.
- `sema.pdf` görsel olarak incelenmedi. Şemanın değişmediği yalnız DRC şema eşliği üzerinden dolaylı olarak doğrulandı.