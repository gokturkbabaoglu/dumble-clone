# v13 PCB inceleme raporu: 12 V gitar amfisi, tek yüzlü kart

## 1. Özet ve karar

Netlist ile kart birebir uyuyor; pin eşlemeleri, kutuplar ve DRC/ERC temiz. 19 telin hepsi yatay ya da dikey, hepsi 25 mm'den kısa ve birbirini kesmiyor. Bu sürümde öne çıkan beş sorun var:

- **Q1 için README yanlış yönlendiriyor.** README "kartta G/S/D yazar" diyor ama böyle bir yazı yok. Standart BF245B çizime göre takılırsa D ile G yer değiştirir.
- **Güç ve hoparlör akımı ince telden geçiyor.** T3 ve T4 sıradan teller. Kalın tel deliği (Ø3,2) kartta hiç yok.
- **Ana GND dönüşü 2,0 mm.** Brif 2,5 mm istiyor.
- **Hoparlör gidiş ve dönüşü yan yana değil.** Dönüş akımı sinyal topraklarından da geçiyor.
- **TDA2003 ve giriş katının çevresi dağınık.** Tel sayısı 19, hedef 8'di.

**Genel karar: DÜZELTME GEREK** (kritik hata yok; birkaç önemli bulgu var).

## 2. Düzeltme kontrolü

Klasörde `ONCEKI_RAPOR.md` yok, bu yüzden önceki bulgu karşılaştırması yapılamadı. Bunun yerine README satır 5'te beyan edilen v13 elle düzeltmelerini kontrol ettim:

| Beyan | Durum | Kanıt |
|---|---|---|
| /V12 köprüsü (x=163 teli), yolundaki çapraz GND izi silindi | Doğru | Telin altında GND izi yok; R17.2 saplaması 160,10'da bitiyor (pcb 33730) |
| Gereksiz paralel RV2.2 teli silindi | Doğru | RV2-Pad2 ağında tek tel var (T2, pcb 34970) |
| Oval GND pedlerine (U1.2/U1.4/TR1.2/TR1.3/D2.1) giren izler silindi | Doğru | Bu pedlere iz yok. TR1 GND izi 48,3/28,42'de, pedin 1 mm önünde bitiyor (pcb 33601). Bağlantıyı kaplama sağlıyor; `unconnected_items` boş |
| U1.5, U1.8 ve D2.2 girişleri düzeltildi | Doğru | U1.5 alttan dikey (35538), U1.8 üstten (35666), D2.2 alttan (36114) giriyor |
| 1,6 mm'lik üç GND kırıntısı silindi | Doğrulanamadı | Dolgu çokgeni elle ölçülemiyor |

## 3. Bulgular

| # | Önem | Bulgu | Kanıt | Öneri |
|---|---|---|---|---|
| 1 | ÖNEMLİ | **Q1 (BF245B) yanlış takılma riski taşıyor ve README hatalı.** README "kartta pedlerin yanında G / S / D yazar" diyor, ama kartta ve yerleşim PDF'inde böyle bir yazı yok. Ayak izinde ped 1=G (56,64), ped 3=D (56,58,92); düz yüz +x yönüne bakıyor. NXP tipi BF245B'de bacaklar 1=D, 2=S, 3=G. Çizime göre takılırsa D ile G yer değiştirir. Baskıda serigrafi de yok. | README satır 45. pcb'de yalnız "K/A" yazıları var (12008, 30735, 30746). `04-ustten-yerlesim.pdf` metninde G/S/D yok. `TO-92_Inline_Wide.kicad_mod` ped tanımları satır 195–221. Kartta `(at 56 64 90)` (12800). | Ayak izinde ped 1 ile ped 3'ün yerini değiştirin; şema pin numaraları aynı kalır, standart BF245B düz yüz çizime göre doğru oturur. Ya da 04 PDF'e G/S/D ekleyin ve README'yi düzeltin. |
| 2 | ÖNEMLİ | **Güç ve hoparlör yolunda ince teller var.** C1 (2200 µF), C2 ve R1 (yani tüm ön kat beslemesi V2/V3) ana /V12'ye yalnız **T4** (18 mm) üzerinden bağlı. **T3** (19 mm) hoparlör akımının tamamını taşıyor. T16, T6 ve T9 da besleme teli. 37 tel deliğinin hepsi 2,6/0,9 mm. README "GÜÇ tellerinde Ø3,2/1,3" diyor, ama böyle bir delik yok ve tablodaki hiçbir telde "GÜÇ TELİ" notu yok. | pcb 35882–35921 (T4/T16 ve delikleri), 34626–34649 (T3). C1 adası: 36090, 36098, 35970. Bütün via kayıtları `size 2.6 drill 0.9`. README satır 15 ve 55–73. | T3 ve T4'ü kalın kablo yapın (Ø3,2/1,3 delik) ya da C1'i C7/D1'in yanına taşıyıp T4'ü kaldırın. README'yi düzeltin. |
| 3 | ÖNEMLİ | **Ana GND dönüşü 2,0 mm.** TB1.2→TB2.2 ve TB1.2→C24.2→C7.2 izleri 2,0 mm. Yalnız U2.3→C23.2→C6.2 parçası 2,5 mm. U2.3/C6.2 ile C7.2/TB1.2 arasında iz yok; bağlantı yalnız kaplamadan geçiyor (178,50/42,70'te biten iz). Brif kaplamada ≥ 2,5 mm ya da kalın kablo istiyor. | TB1→TB2: 33505, 33836, 33497, 33917, 33513, 33441, 33561. TB1→C7: 33609, 34127, 33958, 33465, 33787. 2,5 mm parça: 33860, 33689, 33811, 34086, 33925. `ag_iz_genislikleri.tsv` satır 7: GND 2,0–2,5. | Bu izleri 2,5 mm yapın ya da U2.3→C7.2→TB1.2 arasına kalın kablo koyun. |
| 4 | ÖNEMLİ | **Hoparlör gidiş ve dönüşü yan yana değil.** Gidiş x≈200–205'te (C25.2→201/103,5→T3→J2→TB2.1). Dönüş TB2.2→(181,8/98,5)→x≈187,5–189,4 sütunu→TB1.2 yolunu izliyor. Arada ~11 mm var, ~60 mm boyunca (döngü ~600 mm²). Ayrıca dönüş, (181,8/98,5) düğümünden batıya dallanıp R29.2, R31.2 ve **C21.2** (TDA giriş süzgeci) topraklarından geçiyor. Bu sinyal toprakları hoparlör akımını paylaşıyor. | Gidiş: 34650, 34626, 34674. Dönüş: 33561, 33441, 33513, 33917, 33497, 33836. Batı dalı: 33829, 33762, 33625, 33803, 34030, 34095, 34038, 33457, 33633, 33489, 33529, 33673, 33901. | TB2.2'den gidiş izine paralel, ayrı bir 2,5 mm dönüş izi çekip TB1.2/C7 yıldız noktasına götürün. Sinyal toprağı dalını hoparlör düğümünden ayırın. |
| 5 | ÖNEMLİ | **TDA2003 çevresi dağınık (salınım ve uğultu riski).** Giriş ağı (C22 141/22, R24, C21) U2'den 25–45 mm uzakta. U2+ izi 41 mm. Bu iz U2− düğümüne ~9,5 mm boyunca 0,84 mm, C23 geri besleme düğümüne ~19 mm boyunca 1,2 mm aralıkla paralel gidiyor. Zobel ağı (R27/C24) çıkıştan ~35 mm uzakta; toprağı C24.2'de (184,5/52), U2.3'ten uzak. Ses ayarı sonrası düğüm (C21-Pad1) T7+T5 (31 mm tel) ve ~60 mm alt izle dolaşıyor. | U2+: 36298–36345. U2−: 34706. C23: 34826. Zobel: 34568, 36282, 36290. C21-Pad1: 34207–34342. | C22/R24/C21, R25/R26/C23 ve R27/C24'ü U2'nin dibine alın. Giriş ve Zobel toprağını U2.3'e bağlayın. |
| 6 | ÖNEMLİ | **GND yıldız ya da kat kat değil.** Kaplama adalara bölünmüş ve 4 zil teli (T12–T15, "ZORUNLU") ile birleşiyor. Ön kat toprakları (R6.2 JFET kapı polarması, C5.2, C4.2, C8.2, R16.2, R24.2, R17.2) zincir halinde C1.2'ye (ana depo kondansatörü) bağlanıyor. J1.S hem sol kenar iziyle (x≈37–41, y=32'ye kadar) hem RV4→T13 yoluyla topraklanıyor. Bu, giriş katını çevreleyen bir döngü oluşturuyor. | Teller: 33345–33440. Zincir: 33942, 33569, 33537, 33852, 33974, 33449, 33770, 34054, 34103, 34183, 33617, 34151. J1.S: 33553, 33681, 33714, 34070, 34062, 33950, 33909, 33966, 34175. | Ön kat GND barası tek noktadan TB1.2/C7'ye gitsin. Güç ve hoparlör dönüşleri ayrı yoldan dönsün. J1.S için tek dönüş yolu bırakın. |
| 7 | ÖNEMLİ | **Giriş katı yerleşimi gürültüye açık.** Q1 kapı düğümü (1 MΩ, yüksek empedans) R6.1'e (55/36,5) kadar ~45 mm iz. Q1-D, C10'a ~75 mm'de ve 2 telle (T10, T1) sol kenardan dolaşıyor; T1, kapı izinin (x=56,16) ve C9-Pad2'nin (x=51,09) üstünden geçiyor. U1.7 (bypass) ile C12 arası ~55 mm, araya T8 giriyor; T8 Q1-G izinin (65,6/64–67) üstünden geçiyor. J1.T→R5 29 mm. | Q1-G: 34890–34969. Q1-D: 35306–35409. Bypass: 35562–35665. J1-T: 36394–36409. | R5 ve R6'yı Q1'in yanına, C12'yi U1.7'nin yanına alın. Q1/R4/C10'u döndürerek T1, T10 ve T8'i kaldırın. |
| 8 | ÖNEMLİ | **Tel sayısı 19** (hedef ≤ 8; v12-final 17'den kötü). Çoğu tel yerleşimden kaynaklanıyor ve gerçekte gerekli değil: 4 GND teli (kaplama bölünmüş), 2 V12 teli (C1'in yeri), 2 V2 teli (R1'in yeri), 2 Q1-D teli, 2 C21-Pad1 teli, 2 C19-Pad1 teli, T8 (C12'nin yeri). | `istatistik.json` (19 tel, 232,4 mm). README tel tablosu. | Önerilen yer değişiklikleriyle (madde 2, 5, 6, 7) ≤ 8 tel ulaşılabilir görünüyor. |
| 9 | ÖNEMLİ (kural) | **GND kaplamasında 1,5 mm'nin altında 9 bölge var** (README beyanı; en büyüğü C8 pedleri arasında 5,2×1,1 mm). Kural "1,5 mm altında bakır YOK" diyor. README satır 27 "kartta 1,5 mm altında bakır yok" diyerek satır 5 ile çelişiyor. | README satır 5 ve 27. Dolgu `min_thickness 1.5` (pcb 39078). | Kırıntıları yasak alanla ya da ped boşluğunu büyüterek kaldırın; README'yi düzeltin. |
| 10 | KÜÇÜK | **Mükerrer ve üst üste izler.** R8-Pad1 segmenti 3 kez, C14-Pad1 segmenti 3 kez, Q1-S segmenti 2 kez tekrarlanmış. U1.3→R7 ve U1.5 çıkışında 1 mm aralıklı iki paralel iz üst üste binip yerel olarak ~3 mm bakır oluşturuyor; bu "tek genişlik" kuralına ters. | 35426/35442/35450; 35490/35498/35530; 35730/35738; 34383 ile 34431+34359; 35522 ile 35482. | Temizleyin. |
| 11 | KÜÇÜK | **Üretimde köprü riski.** F1.2 pedi (P4 ağı: sigortadan sonra, anahtar/diyottan önce) ile /V12 izi arası tam **0,80 mm** (y=73,5). TB1.1 izi ile /V12 arası ~0,95 mm (y≈71). Burada bir köprü anahtarı ve ters polarite diyodunu devre dışı bırakır. | F1.2 (175,5/73,5) Ø4 → kenar 177,5. /V12 x=179,55, 2,5 mm → kenar 178,30 (36002). TB1 izi 34551. | Burada ≥ 1 mm bırakın (/V12 izini 0,5 mm doğuya kaydırın). |
| 12 | NOT | U2 soğutucu çizimi kartın üst kenarını 7,5 mm aşıyor (y=1,98'e kadar; kart kenarı 9,48). Mekanik açıdan kontrol edilmeli. | Ayak izi satır 216–224 (Dwgs.User). | Kasa/soğutucu ölçüsüyle karşılaştırın. |
| 13 | NOT | **TDA geri besleme kolu (U2.4→R25) 2,0 mm: tasarımcıya katılıyorum.** Akım ~6 V / 222 Ω ≈ 27 mA. Kol, U2.4 pedinden ayrı bir izle (Kelvin) alınmış, hoparlör akımını taşımıyor. Kenara 1,12 mm. | 34584, 34617, 34559 | Değişiklik gerekmez. |
| 14 | NOT | **J2 R–RN arası ~0,15 mm** ev baskısında büyük ihtimalle köprülenir. Zararsız: RN boşta, fiş takılı değilken zaten R'ye değiyor. | DRU "J2 RN bosta pin" kuralı | Olduğu gibi kalabilir. |
| 15 | NOT | **ERC eksik çalışmış olabilir.** ERC'deki tüm uyarılar `lib_symbol_issues` (sistem kütüphaneleri bulunamamış). netlist'in kaynağı deney kopyası (`deney/adim4/a1c/c64/...`). Şema eşliği 0 olsa da asıl şemayla aynılığı bu klasörden doğrulanamıyor. | `erc.json`; `netlist.net` satır 4 | Asıl şemayla dosya karşılaştırması yapın. |

## 4. Doğru bulunanlar

- **Netlist ↔ `pedler.tsv`:** 50 ağın hepsini, her düğümü tek tek karşılaştırdım; uyumsuzluk yok. U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2 ve F1 tümüyle doğru. J2.RN bağlantısız.
- **LM386 (DIP-8):** pin sırası saat yönünün tersine doğru (1–4 alt sıra soldan sağa, 5–8 üst sıra sağdan sola). Ağlar doğru: 1=R8, 2=GND, 3=+IN (P2), 4=GND, 5=OUT, 6=V2, 7=C12, 8=C11.
- **TDA2003:** 1=+IN, 2=−IN, 3=GND, 4=OUT, 5=/V12. Tek pinler bir sırada, çift pinler öteki sırada. Pedler 2,6×3,4 mm; çapraz boşluk ≈ 0,76 mm (hesapla doğrulandı).
- **Kutuplar:** elektrolitiklerin + ucu (ped 1, köşeli) doğru: C1, C3, C5, C7, C8 besleme tarafında; C9 kaynağa; C11 R8'e; C12 U1.7'ye; C14 U1.5'e; C22 U2+'ya; C23 R26'ya; C25 U2.4'e. D1 katodu (ped 1, "K" yazısı ve bant) /V12'de. D2 katodu solda, GND'de; anot R3'te.
- **Teller:** 19 telin hepsi tek parça ve yatay/dikey; en uzunu 22 mm. Birbirini kesmiyor, başka telin deliğinden geçmiyor. T2, T4, T5, T8, T9, T11, T16, T17 ve T19'u koordinatlarla gövde ve pedlere karşı ayrıca kontrol ettim; değmiyorlar. Gövde yasak alanları DRC'den 0 ihlalle geçiyor.
- **Sabit genişlik:** /V12, /V3, TB1→F1→P4, P5→D1, U2.4→C25→hoparlör (J2.T/R, TN→TB2) 2,5 mm. /V2 istisnası (U1.6'ya son 2,0 mm parça, 35154) doğru. Diğer ağlar 2,0 mm; tablodaki en ince değer en kalınla eşit.
- **Ped boyutları:** pedler bağlandıkları izden kalın (2,7 > 2,5; 3,6 > 2,5; J2.R 2,6 > 2,5; delik 2,6 ≥ 2,5).
- **Oval pedler:** iz uzun uçtan giriyor (U1.1/3/5/6/7/8, TR1.1, D2.2); pinler arasından iz geçmiyor.
- **Halka:** halka ≥ 0,35 mm (en küçük 0,4 mm: oval 1,6/0,8 ve RN).
- **Kenar:** kenar ≥ 1 mm (LED izi 1,1 mm; geri besleme izi 1,12 mm). Tek istisna J2.S (0,2 mm, beyan edilmiş).
- **DRC:** 209 uyarının hepsi serigrafi uyarısı. Bağlantısız öğe 0, şema eşliği 0.
- **Ön panel sırası:** J1 < RV4 < RV1 < (SW1 boşluğu) < RV2 < RV3 < J2 < D2 sırası doğru.

## 5. Doğrulanamayanlar

- GND kaplamasının ana dönüş yolu boyunca gerçek genişliği ve README'deki 9 dar bölgenin ölçüsü. Görseller düşük çözünürlüklü, dolgu çokgeni elle ölçülemiyor.
- Kaplamanın oval GND pedlerine (U1.4, TR1.3, D2.1) uzun kenardan değip değmediği.
- Asıl şemanın bu klasördekiyle aynı olup olmadığı (klasör dışında).
- Jak, anahtar ve soğutucu ölçüleri: brifte geçen `parca-gorselleri/` klasörü pakette yok.
- Elinizdeki BF245B'nin üreticiye göre bacak sırası.
- `06-teller-ustten.pdf` içindeki tel numaraları ve lazer PDF'inin ölçeği.