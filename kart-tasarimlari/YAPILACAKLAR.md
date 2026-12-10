# Yapılacaklar — kullanıcı kararları (2026-11-28, son güncelleme 2026-12-08)

## BASILAN E11'DE ÇIKAN SORUNLAR (kullanıcı, 2026-12-10) — sonraki revizyonda düzelt
Kullanıcı bütün parçaların ölçülerini 9 Kasım'da vermişti (bulut oturumu, kaydı bu bilgisayarda yok); ölçüler kartlara geçmemiş. Hata Claude'da.
- [ ] **F1 sigorta yuvası ayak izi yanlış.** Kartta 10 mm bacak aralığı / 23×9 gövde / 1,3 delik (v2 `params.py`, 09.11, kaynak yazılmamış). Gerçek yuvaya uymuyor.
  Geçici çözüm (kullanıcı): **F1 ile D1 yer değiştirir.** Seri hat TB1+ → F1 → anahtar (P4/P5) → D1 → +12 V; değişince TB1+ → diyot → anahtar → sigorta → +12 V, koruma aynen çalışır.
  Sigorta → D1 delikleri (15,24 mm, 1,6 mm delik), yön fark etmez. Diyot → F1 delikleri (10 mm): **anot (bantsız) TB1 tarafındaki üst deliğe (F1.1, y 63,8), katot (bantlı) alttaki deliğe (F1.2, y 73,8, anahtara giden)**. 1N5822 gövdesi uzun: gerekirse dik tak. Ters takılırsa amfi hiç akım almaz (zarar yok, ses yok).
- [ ] **J1 giriş jakı ayak izi yanlış** (basılı kartta oturmuyor; muhtemelen bacaklar sağ/sol kaçık). Şimdilik panel tipi jak + kablo.
- [ ] **J2 kulaklık jakı:** bacaklar 1,6 mm deliklere geniş. **R ile RN pedleri arası 0,29 mm** (kural 0,8). RN hiçbir yere bağlı değil → birleşirse sorun yok; RN bacağı lehimlenmeyebilir/kesilebilir. Lehimlemeden önce RN deliğine giren bacağın S ve TN ile sürekliliği OLMADIĞINI ölç (J2 bacakları gerçek parçada hiç ölçülmedi).
- [ ] **Önceki deneme kartı:** delerken Claude bir kondansatörün yerini yanlış işaretledi ve "olur" dedi; kart öyle kaldı, bir direnç kondansatörün altından geçiyor. Hangi C ve R olduğu kullanıcıya sorulacak; yeni kartta ikisinin ayrı durduğu kontrol edilecek.
- [ ] **Parça ölçülerini yeniden al ve depoya yaz** (ör. `kart-tasarimlari/PARCA_OLCULERI.md`): en az F1 yuvası, J1, J2. Üretimden önce her özel ayak izinin kaynağı listelenecek (kullanıcı ölçümü / datasheet / TAHMİN); tahmin olan her ölçü kullanıcıya onaylatılacak.

## EN GÜNCEL (2026-12-08)
**Tam açıklama (tek belge):** `DURUM_2026-12-08_URETIM_ONCESI.md`.
**Üretim adayı: E11 = v2.5.5** (`../guncel/1_v2.5.5_E11_…`; E9 + vida delikleri + easter egg; DRC 0/0; lazer dosyaları hazır, flaşta, 178 × 98,2 mm).
**Osman'ın E13'ü (v2.5.6)** PR #15 ile ayrı dala birleşti: `osman/v2.5.6_E13-kenar-duzeltmesi` (main'e bağlı değil). Raporlar o dalda: `degerlendirme/2026-12-04_bagimsiz-test/`. Kullanıcı benimseyene kadar "en güncel" = E11.

Basmadan önce:
- [ ] **E11 kenar sorunu (08.12'de ölçüldü, Osman'ın bulgusu doğru):** pot sırası altındaki C10 ağı (x 37–91) ve RV2 çıkışı (x 129–158) alt kenara ~0,25 mm; J2.S izi 0,75 mm. GND kaplama sol/sağ/alt kenara 0,25 mm: `.kicad_dru` "On panel jak cevresi kenar" istisnası (`A.intersectsCourtyard('J1')`) bütün kaplamaya uygulanıyor; düzeltme `&& A.Type != 'Zone'`. **Karar (kullanıcı):**
  1. E13'ü benimse (179 × 99, plakette ~0,5 mm pay; lazer dosyası yok),
  2. E11 boyunda kal: pot altı iki izi o bölümde incelt/kaydır + dru düzelt, lazeri yeniden üret (Claude'un önerisi),
  3. E11'i olduğu gibi bas, dış hattı çizginin dışından kesip eğele.
  - 08.12: E13'ün lazer çıktıları üretildi (aynı araçlar, `deney/v2.5.6_E13_lazer_2026-12-08/`, git dışı) ve flaşa `E13_v2.5.6_E11-tabanli-kenar-duzeltmesi_Osman/` olarak kondu (sha256 doğrulandı). E13 179,00 × 99,20 mm: 100 mm kenarda her yanda yalnız ~0,4 mm pay.
- [ ] **R28 / kulaklık jakı (J2) — KARAR 08.12: şimdilik olduğu gibi kalsın** (yalnız kulaklık takılacak; bir sonraki revizyonda düzeltilecek): J2 gövdesi (S) GND'de değil, R28 (10 Ω) / R29 (330 Ω) orta noktasında. Normal kulaklıkta sorun yok (≈ −33 dB). Kendi toprağı amfi GND'sine başka yoldan da bağlı bir cihaz (ses kartı, şarjdaki laptop, ortak topraklı pedal) takılırsa gövde GND'ye kısalır: R28 tam çıkışı görür, 3,3² / 10 ≈ **1,1 W** → 1/4 W direnç yanar; karşı cihaz da zayıflatılmamış tam seviye alır. Seçenekler: (a) J2'yi "yalnız kulaklık" diye etiketle, (b) **R28'i 2 W direnç yap** (Claude'un önerisi; bakır değişmez, kartta yer ölçülecek), (c) klasik L-pad: S = GND, seri direnç çıkış–uç, şönt uç–GND (şema değişir, kullanıcı kararı).

Takarken (E11 ya da E13):
- [ ] Q1 BF245B: ayak izi G-S-D, NXP D-S-G, kartta yön işareti yok → gate'i diyot kademesiyle bul.
- [ ] F1 gecikmeli (T) 1 A.
- [ ] U2.5–U2.3 arasına alttan 100 nF seramik.
- [ ] TDA2003 soğutucusu ≤ ~28 °C/W; U2 çevresi dar, gerçek parçayla prova.
- [ ] İsteğe bağlı: C23 470 µ → 1000 µ (bas kesimi 158 → 76 Hz). J1 T/TN bacaklarını lehimlemeden önce ölç.

## ÖNCEKİ DURUM (2026-12-03 akşam; E9/E11 ile aşıldı)
**Rehber:** `00_HANGISI_NE.md` (bütün sürümler, yeni adlar). **Dönüm noktaları:** `DONUM_NOKTALARI.md`.

Durum: elle çizilen kart bitti. Elde iki aday var:
- **E7 = v2.5.0**: kullanıcının son el çizimi, flaştaki hal (03.12'de doğrulandı). DRC 0/0.
- **E8 = v2.6.0**: E7 + Claude/inceleyici düzeltmeleri. İki bağımsız puanlamada da 1. (73,9 ve 82,4; E7 65,5 ve 79,8).
Kopyalar `../guncel/` içinde. `v2-CALISMA-KLASORU_…` (KiCad çalışma klasörü) ESKİ halde (02.12 13:24): devam edilecek kart seçilince oraya kopyalanacak (önce sorulacak).

Sıradaki işler:
- [ ] **Karar (kullanıcı):** üretilecek kart E8 mi, E7 mi? (İki inceleme de E8 diyor.)
- [ ] Seçilen kartın kopyasında (asıl yedeğe dokunmadan):
  - [ ] Pot sırası altındaki RV2 çıkışı ve Gain girişi izleri kenara 0,2 mm: en az 1 mm içeri al (iki inceleme de istedi).
  - [ ] R33 (hoparlör yolu): 0R direnç değil 0,8 mm bakır tel.
  - [ ] E7 seçilirse: C6 (100 nF) U2'nin yanına (şu an 62 mm uzak).
  - [ ] İsteğe bağlı: kart yüksekliği 98,3 → ~96 mm (10×20 plakette kesim payı), C7'yi U2'ye yaklaştır, pedlere teardrop.
- [ ] E8 için montaj çıktısı: W1–W3 GND telleri ve R33 yalnız Eco1.User'da çizili, toner/lazer çıktısında görünmez.
- [ ] **Üretim (Creality Falcon 2 40 W, diyot lazer):** bakır kesilmez. Bakıra mat siyah boya → lazerle bakır OLMAYACAK yerlerin boyası kazınır (B.Cu negatif + aynalı SVG, Edge.Cuts ile) → FeCl₃ / persülfat → delme → dış hat testereyle (FR4 lazerle kesilmez). Önce "50 mm – kumpasla ölç" ölçeğiyle küçük bir test.
- [ ] Montaj notları: F1 gecikmeli (T) 1 A; TDA2003'e soğutucu; Q1 BF245B bacak sırası veri sayfasından doğrulanıp silk'teki G/S/D'ye göre takılacak.
- [ ] İstenirse: elle kartlar ve yedekler git'e işlenecek (şu an git dışı); yeniden adlandırma da henüz commitlenmedi.

## 3. adım: kullanıcı kartı kendisi tasarlayacak (2026-11-30, tamamlandı)
**Dönüm noktaları / yedekler:** hepsi `DONUM_NOKTALARI.md` içinde (ana dönüm noktası: A2, 2026-11-30 23:48, bütün parçalar yerleşmiş).

1. ve 2. adım ile gece akışı bitti (v12-final, v13, v14 commitli; ayrıntı DURUM.md sonunda). Otomatik yerleşim ve yönlendirme artık yapılmayacak.
- Kullanıcının sözü: "yeni adımda kartın sadece şematiğini sana aktartıp düzenlemelerini tamamen kendim yapmayı düşünüyordum."
- Claude'un işi: yalnız şematiği yeni, boş bir KiCad kartına aktarmak (bütün parçalar ayak desenleriyle ve bağlantı çizgileriyle, yerleştirilmemiş, iz çizilmemiş). Aşağıdaki kurallara uyan ayak desenleri ve DRC kuralları (.kicad_dru) hazır gelir.
- Yerleşim, iz ve tel düzenlemelerinin TAMAMINI kullanıcı kendisi yapar. Claude kendiliğinden yerleştirmez, yönlendirmez; yalnız istenince yardım eder (DRC, kontrol, yayın vb.).
- Başlamadan önce kullanıcıya sorulacak: yeni kart hangi klasörde olsun (öneri `v15-elle/`), ön panel parçaları (jaklar, potlar) eski konumlarında mı gelsin, boş mu?
- Aşağıdaki "Değişmeyen kurallar" kartın kuralları olarak geçerliliğini korur.
- **Yapıldı (2026-11-30):** boş kart `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/` klasöründe (v12-final ayak desenleri, .kicad_dru ve ağ sınıfları: Guc 2,5 / Ince 2,0). Ön panel (J1, RV4, RV1, RV2, RV3, J2, D2) eski konumunda, kilitsiz; montaj delikleri ve diğer parçalar kartın altında yığın halinde; çerçeve yok (kullanıcı çizecek). İz, kaplama, çizim yok. Teller F.Cu izi olarak çizilir (en az 0,5 mm). Yığın `araclar/bloklara_ayir.py` ile işlevsel bloklara ayrıldı (GİRİŞ, LM386, TON, ÇIKIŞ, GÜÇ, MONTAJ); her parçanın altında değer + bacak bağlantıları notu (User.Comments). Ön panel kilitlendi; sıra GİRİŞ · DRIVE · GAIN · [SW1 x=107,5] · ISF · VOL · KULAKLIK · LED · [GÜÇ x=204]. Anahtar gövdeleri için yasak bölgeler (kural alanı, F+B.Cu, panelden 25 mm derin): SW1 100,5–114,5 / GÜÇ 194,5–213,5. Ölçüler satıcı çiziminden, kumpasla doğrulanmadı. Kablo pedleri bölgelerin hemen arkasında (y=97, 7,62 aralık, kilitsiz): P3 Dark / P2 orta / P1 Bright x=99,88/107,5/115,12; P4 orta / P5 alt x=200,19/207,81.

## JP1 kaldırıldı (2026-11-30)
- Geçmiş: JP1 kart v2'de (9 Kasım, d0b8dcb) "ölçüp doğruladıktan sonra" takılacak güvenlik köprüsü olarak eklenmişti; J1'in bacakları stereo jak görselinden tahmin edilmişti, yanlışsa doğrudan GND izi gitar sinyalini kısa devre ederdi.
- Kullanıcı J1'i ölçtü: en içteki bacak T, ortadaki TN, en dıştaki S (GND); jak boşken T–TN kısa, fiş takılınca açılıyor. Ayak deseniyle birebir uyuşuyor.
- Kullanıcının kararıyla JP1 **yalnız `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/`** kartında kaldırıldı (şematik + netlist.net; J1.TN doğrudan GND). Kullanıcı: "diğerlerinde kaldırma sadece şu an açık olan dosyada kaldır". Ana şematik (kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19), alışveriş listesi (README), eski sürümler ve yedekler/ JP1'li haliyle kalır.

## Kenarda kayıtlı fikirler (unutulmasın, şimdilik kullanılmıyor)
- **Parçayı atlama gibi kullanmak** (kullanıcı, 2026-11-30 01:05): eksenel direnç/diyot/film kondansatörün bacakları arasından alt yüz izi geçirmek; gerekirse bacak aralığı 10,16 → 12,7/15,24 mm. Denendi (r15, R_ARALIK=15,24): aynı tohuma göre 3–4 tel az (9–13 tel), ama 3–8 açık kaldı.
- **Şematiği kopyala-yapıştır** (kullanıcının sorusu): denendi, en kötü sonuç (12–16 açık, 11–20 tel).
- **Güç bölümü önerisi** (DURUM.md "Güç bölümü analizi"): U2 altında dikey GND omurgası, V12 doğusunda, hoparlör gidiş-dönüşü doğu kenarda yan yana, 1 kalın GÜÇ TELİ. Montaj delikleri MH2 (209,16) / MH5 (209,5;80,9) unutulmasın.

## Eski adımlar (tamamlandı)

**Çelişki kuralı:** kullanıcının istekleri çelişirse her zaman en son istek geçerlidir.

## Değişmeyen kurallar
- Şematik ve alışveriş listesi KESİNLİKLE değişmez.
- Tek yüz B.Cu (lazer + asit). Boşluk ≥0,8 mm, tercihen 1 mm.
- GND kaplamanın en dar yeri 1,5 mm (izler zaten 2,0 / 2,5 mm).
- Teller: en fazla 25 mm, tek düz parça, hiçbir parçanın altından ya da üstünden geçmez.
- Ön panel (jaklar, potlar) olabildiğince sabit.
- **Sabit iz genişliği:** sinyal izleri 2,0 mm, güç izleri 2,5 mm. Her iz baştan sona tek genişlikte olacak (boğum yok).
  - Güç izleri (2,5 mm): besleme hatları (V12, V2, V3 ve besleme girişi), TDA2003 çıkışı → hoparlör yolu, ana GND dönüşü. Geri kalan her şey 2,0 mm.
  - Tek istisna: V2'nin U1'in 6. bacağına giren son kısa parçası 2,0 mm.
  - Ana GND dönüş yolu (TB1.2 ↔ U2.3 ↔ C7/C25 ↔ TB2.2) kaplamada en az 2,5 mm genişlikte.
- **Pedler:** her lehim pedi bağlandığı izden kalın olacak, delerken zorlamayacak kadar büyük olacak. TDA2003 pedi 2,6×3,4 mm.
  - İstisna, 2,54 mm aralıklı parçalar (U1 opamp, TR1 trimer, D2 LED): **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik. İz 2,0 mm kalır, pede uzun ucundan girer. Pinler arasından iz geçirilmez, pedler arası boşluk 0,8 mm'nin altına indirilmez.
- Teller yalnız yatay ya da dikey olacak, çapraz tel kalmayacak.

## 1. adım — v12 final
v12'den yola çıkılır: parçalar elle birbirine yaklaştırılır, **yönleri (dönüşleri) aynı kalır**, sıraları ve genel düzen korunur; kartın kısa kenarı olabildiğince kısaltılır. Bu yolla olmazsa bilinen yöntemle (otomatik yerleşim/tavlama) yapılır. Sonuç `../eski/v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/` klasörüne kaydedilecek.
- [ ] **Küçültme:** kart olabildiğince derli toplu ve küçük olacak; mümkünse 185×96'nın da altına inilecek. Sabit iz genişliği küçültmeden önceliklidir.
- [ ] **Teller:** bu adımda tel sayısı sınırı yok.

## 2. adım — derli toplu yeni sürüm
Kullanıcı isterse "önceki tarzda devam" diyerek 1. adımın sonucuna dönülebilir; o sonuç commitlenmiş olmalı.
- [ ] Şematik topolojisi (bağlantılar) bozulmadan karmaşa azaltılacak. İstenirse şematik görünümü yerine daha derli toplu bir yerleşim kullanılacak.
- [ ] **Düzen:** hazır amfi kartlarına benzer bir sinyal akışı: giriş → ön katlar → ton → çıkış katı, güç ayrı bir bölgede.
- [ ] **Teller:** hedef en fazla 8 tel (yedek ve güç telleri dahil her fiziksel tel); ulaşılamazsa 8'i olabildiğince az geç.
- [ ] **Ses kalitesi / parazit:**
  - Hassas sinyal yollarını güç ve hoparlör yollarından uzak tutmak.
  - Gidiş ve dönüş yollarını (örneğin hoparlör) yan yana götürmek.
  - GND yıldız ya da kat kat bağlansın; büyük akım dönüşleri ayrı yoldan gitsin.
  - Girişleri kısa tutmak.
  - Gereken bütün önlemleri almak.

## Gece çalışma akışı (kullanıcının "başla" komutuyla)
1. 1. adım: birkaç küçültme denemesi; daha fazla küçülmeyeceği görülünce sonuç `../eski/v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/` klasörüne konur, commitlenir, bağımsız `claude -p` incelemesinden geçirilir.
2. İnceleme raporu değerlendirilir, sonra 2. adımdaki sinyal akışlı topoloji denenir.
3. 2. adımda birkaç denemeden sonra beklenen verim alınmazsa farklı amfi yapımcılarının kart düzenleri (topolojileri) örnek alınarak denenir.
4. Bilgisayar sabaha kadar açık; uyku engeli systemd-inhibit ile. Her sürüm ayrı klasörde ve commitli olur, sabah rapor hazır olur.

Logo/yazı kapsam dışı, en sona bırakıldı.
