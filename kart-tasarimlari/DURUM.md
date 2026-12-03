# Kart çalışma durumu

> **EN GÜNCEL (2026-12-03 akşam):** elle çizilen kart bitti. Kullanıcının son el çizimi **E7 = v2.5.0** (flaştaki hal), en iyi model **E8 = v2.6.0** (iki bağımsız puanlamada 1.). Bütün klasörler sürüm numarasıyla yeniden adlandırıldı: rehber `00_HANGISI_NE.md`, dönüm noktaları `DONUM_NOKTALARI.md`, sıradaki işler `YAPILACAKLAR.md` "EN GÜNCEL". Aşağıdaki günlük eskiden yeniye; içindeki eski adlar (v12, elle-cizilen …) yeni klasör adlarının içinde geçiyor.

(Eski başlık: Kart v6 çalışma durumu, gece otomasyonu)

Son güncelleme: 27 Kasım 2026 04:10

## Kurallar (kullanıcıdan)
- Şema ve alışveriş listesi DEĞİŞMEZ (şema dosyası kaynaktan aynen kopyalanır).
- Tek yüz (B.Cu). İz ≥ 1,5 mm, tercihen 2 mm+. Boşluk ≥ 0,8 mm, tercihen 1 mm+. Pedler olabildiğince büyük.
- Atlama telleri (zil teli): az, kısa, parça gövdesi üstünden geçmez.
- Kart hiçbir kenarda 190 mm'yi geçmez; boyut olabildiğince korunur. Ön panel sırası ve X konumları sabit.
- Lazerle boya yakma + asit: alt bakır negatif + aynalı çıktı.

## Araçlar
`araclar/`: kutuphane.py (büyük ped), kur.py (kart kurulumu), yonlendir.py (Freerouting),
islem.py (teller, genişletme, kaplama, istatistik), hepsi.py (tek komutla sürüm), cikti.py (baskı dosyaları), deney.py (yerleşim taraması).

## İlerleme
- [x] Kurulum (Freerouting 2.6.0 + Java 25 taşınabilir), kilit engeli
- [x] Büyük padli kütüphane, kart kurulumu, şema eşliği 0
- [x] Yerleşim taraması: derinlik artırmak tel sayısını azaltmıyor (×1,45 derinlikte bile ~25 geçiş)
- [x] Yerleşim iyileştirici (yerles.py, tavlama): kesişme 50→17, ped üstü 72→19 (96 mm korunarak)
- [x] Freerouting 2.6 hatası bulundu: 'necked retry' izleri 0,15 mm'ye indiriyordu -> router.neck_width_um=1500
- [x] Freerouting üst yüz geçişleri uzun/kıvrık tel üretiyor -> yaklaşım değişti: yalnız alt yüz yönlendirme,
      GND kaplama ile, kalan eksiklere kendi düz tel bulucum (islem.py tamamla)
- [x] Yeni akış denendi (96/110/125 mm): 12-19 eksik + ~15 tel. Kök neden: yerleşimin kaçınılmaz kesişmeleri
      (ör. RV2 orta ucu RV3'e giderken RV2'nin yan uçlarının ağlarını kesiyor). Alan büyütmek tek başına çözmüyor.
- [x] Tel bulucu: yasak bölge = parça GÖVDESİ (F.Fab, bacak çizgileri hariç) +0,3 mm; tel ucu gövde dışındaki
      parça pedine de girebilir (delik 1,2 mm'ye büyütülür, Osman'ın yöntemi)
- [ ] Güçlü tavlama (kesişme ağırlığı 20, 60 bin tur, 9 koşu) -> en iyi yerleşimleri yönlendir
- [ ] v1

## 07:05
- GND ada adayları hatası düzeltildi (adaylar artık adanın kendi dolgu parçasında); tel uçları kenardan ≥2 mm içeride.
- tamamla hızlandırıldı (15+ dk -> ~1,5 dk): ızgara önbelleği, yakın çift araması, ağ başına süre sınırı.
- En iyi: h8t_96_3 c40 (Freerouting üst yüzü tel olarak kullanıyor): 3 bağlantısız (J2 çevresi + 1 GND adası), 2 ped-ped boşluk (R19/R30), 2 tel yasak bölgede.
- yerles.py: kutuya pedler dahil (ped-ped boşluk), TB1/TB2 dönüşü sabit (90°). Yeni tavlama sa9_* çalışıyor.

## 10:30
- tamamla: önce alt yüz bakır (düz / L / A* ızgara) dener, olmazsa tel. J2 ağları böyle bağlandı.
- Tel–gövde mesafesi tel genişliğini hesaba katıyor (yasak bölge ihlali giderildi).
- U2.3 (TDA2003 GND) sorunu: pin 1/5 arası 1 mm, V12 + tellerle çevrili kaplama adası. Çözüm: yönlendirmeden önce U2.3'ten aşağı 11 mm GND saplaması (DSN'de B.Cu yasak bölge, al'da iz). h11t_8L çalışıyor.
- w60d (h9t_8L c60 + elle düzeltme): GND tamam, yalnız C25-Pad1 (U2.4 çıkışı) bağlantısız — yedek.
- araclar/yayinla.sh: deney -> vN (çıktılar, README, inceleme paketi).

## 09:55
- v1 yayınlandı + bağımsız inceleme: KRİTİK (Q1 bacak sırası), ortak delik 0,8 mm kalmış, hoparlör yolu telde, V12 dolambaçlı.
- v2: Q1 G/S/D yazıları + README uyarısı, ortak delikler gerçekten 1,2 mm, R29 üstündeki delik kaldırıldı, dallanan tel yok, teller 222→196 mm (12 fiziksel tel). DRC 0/0/0. İnceleme çalışıyor.
- Yeni araçlar: kopru.py (hedefli tel), iyilestir.py (tel kısaltma), islem buda/ortakdelik.

## 10:15
- v2 inceleme: DÜZELTME GEREK (kritik yok). Ana bulgu: U2.3 (güç katı GND) adası ana GND'ye yalnız 2 telle bağlı; hoparlör ve V12 yolları hâlâ zayıf.
- Denenen: V12'yi söküp bakırla yeniden bağlama (V12 132 mm, ince kısım 95→56 mm) ama U2.3 adası ayrı kalıyor (C21 giriş ağı + C25 yolu da duvar). gndkopru.py (sinyal izini kısa telle köprüleyip GND'yi birleştirme) U2.3 için aday bulamadı.
- Araçlar: etiket.py (Q1 G/S/D dışarıda), README fiziksel tel tablosu + zorunlu GND tel notu, GND saplaması yerleşime göre boylanıyor.
- Çalışan: GND ağırlıklı yeni yerleşim + yönlendirme (h15_*).

## 10:50 — oturum sonu durumu
- v1, v2, v3 commitli (DRC 0 ihlal / 0 bağlantısız / şema eşliği 0). v1 ve v2 bağımsız incelendi; v3 incelemesi kota nedeniyle ERTELENDİ (13:20'den sonra: `python3 araclar/inceleme.py calistir v3`).
- En iyi sürüm: v3 (= v2 bakırı + Q1 etiketleri + düzgün README). Baskıya geçmeden önce açık konular:
  1. U2.3 (TDA2003 GND) adası ana GND'ye yalnız T10/T11 telleriyle bağlı (zorunlu teller).
  2. Hoparlör çıkışı ve J2.TN→TB2 büyük ölçüde telden; V12 yer yer 1,5–1,6 mm.
  3. Q1 BF245B bacak sırasını parçanın veri sayfasından doğrula (pedlerde G/S/D yazıyor).
- Sonraki adım (v4): güç katı (U2, C1, C7, C25, R25–R27, TB1/TB2, F1, D1) için elle/kısıtlı yerleşim; GND ağırlıklı yerleşim (deney/sa12_1, h15_1) GND'yi 2 adaya indirdi ama J2 ve F1–P4 bölgesi tıkalı.

## 28 Kasım 01:20–05:10 — v4 hazırlığı (gece)
- Kullanıcı isteği: ön panel dışında tüm parçalar yer değiştirebilir; ince halka / ince iz / boğumlanma olmasın; sinyal yolları korunsun; testleri bilgisayar yapsın.
- Boğumlanmanın kaynağı bulundu: (1) Freerouting `neck_width_um=1500` ile 2,0 mm sınıflı ağları bile 1,5 mm çiziyordu; (2) `genislet` iz iz farklı genişlik veriyordu. Düzeltme: `NECK_UM` ayarı, yeni `genislet2` (ağ başına tek tip genişlik), tamamla bakırı 2,0 mm.
- Halka: küçük pedlere (min < 3 mm) artık ortak delik (1,2 mm) yok; DIP-8 ped 4,0×1,74, trimpot/LED 1,74×3,8.
- Yerleşim: hareket yarıçapı sıcaklıkla küçülür (büyük yer değiştirme mümkün), sinyal koruma cezası (giriş ağları ↔ güç/hoparlör ağları < 8 mm).
- `araclar/gece.py`: toplu deneme (yerleşim → yönlendirme → bitirme → puan), özet `deney/gece/ozet.tsv`.
- 1. tur hatası: T0=60 çok sıcak, tavlama başlangıçtan iyiye inemedi; NECK 2000 yönlendirmeyi zorladı (9–10 eksik). 3. tur: T0 3–8, NECK 1500/1800/2000 karışık.

## 28 Kasım 08:00–09:20
- v4 (v3 yerleşimi + bakır profesyonelleştirme) ve v5 (v4 + inceleme düzeltmeleri) yayınlandı, DRC 0/0/0, commitli (push yok).
  - Yeni araçlar: `islem.py itele` (ince parçayı uç kaydırma / 45° kaçış kıvrımı ile 2,0 mm'ye çıkarır, açılar 0/45/90 korunur),
    `genislet2` (ağ başına tek tip genişlik), `damla.py` (ped–iz damla birleşimi, DRC'ye takılan silinir), `pedbuyut.py`,
    `v4hazirla.sh` (hepsini sırayla uygular). 2,0 mm altı iz %39,6 → %9,7.
  - v4 incelemesi yeni bulgu: GND kaplaması kenara 0,1 mm (DRC kaçırdı). v5'te kaplama 1 mm içeride; yayınla.sh ayrı kontrol yapıyor.
  - v5 incelemesi: DÜZELTME GEREK — kalan konular güç katı yerleşimi (U2.3 GND adası tellerde, hoparlör telde, V12 dolambaçlı) ve kaplamanın en dar yeri 1,0 mm.
- Tam yeniden yerleşim denemeleri (gece.py, ~90 deneme): hiçbiri tam bağlı çıkmadı (en iyi 1–2 eksik, tel 150–260 mm). v3 yerleşimi hâlâ en iyi taban.
- Güç katı için elle tohum (`deney/guc_tohum.json`: U2 çıkışı sağa, C25/R27/C24 sağ kenarda, D1–C7–U2.5 kısa V12, TB1/F1/anahtar pedleri ayrı sıra) + yalnız güç bölgesi hareketli tavlama.
  - g202: güç/hoparlör/V12 TAMAMEN BAKIR, tel 77 mm; 4 eksik (J2 R–T köprüsü kopru.py ile çözüldü; U1-BYPASS, RV2–RV3, bir GND adası kaldı). Aynı yerleşim 4 farklı tohumla yeniden yönlendiriliyor (deney/r202_*).

## 28 Kasım 09:20–11:45 — v6, v7
- v6 (= g202 güç katı yerleşimi, C23.2 için sola GND saplaması `EXTRA_STUBS`, tohum 3; kopru + iyileştir): DRC 0/0/0, kaplama-kenar 1,05 mm.
  - V12, hoparlör sinyali ve güç girişi hattında tel yok. U2.3, C7.2, C2.2, C24.2, C23.2 aynı bakır adada.
  - Bedeli: GND kaplaması 9 ada (v5'te 4), teller 17 / 205,8 mm, 27 geçiş deliği.
  - İnceleme: DÜZELTME GEREK, kritik elektrik hatası yok. Bulgular:
    (1) 4 tel ucu 0,8 mm delikli pedde (son_islem zinciri ortakdelik(b)'yi atlamıştı);
    (2) güç katı GND dönüşü TB1.2 ↔ U2 adası ↔ TB2.2 telden geçiyor (T6, T13);
    (3) T17 gereksizdi (J2.R zaten bakırla bağlı); RV2–RV3 ağı uzun; R25.2 soğutucu alanı içinde olabilir; README çelişkileri.
- v7 = v6 + düzeltmeler: `araclar/telped.py` ile 4 ped 1,2 mm; T17 + iki geçiş deliği silindi, J2.R düzgün T birleşimi (2,0 mm, 45°); rapor.py README metinleri düzeltildi. DRC 0/0/0. Teller 16 / 201,8 mm, 25 geçiş deliği.
  - Kaplama en ince şeridi 1,5 mm denendi: 13 ada, 3 bağlantısız → 1,0 mm kaldı (README'de gerekçesiyle yazılı).
- AÇIK (yapısal): V12 U2.5 → C7.1 → C2.1 → D1 yolu U2 GND adasını TB1.2'den ayırıyor. Tek yüzde çözüm için güç katı topolojisi yeniden düşünülmeli
  (ör. anahtar telinin düzlemsellik kırmasından yararlanıp P5/D1/C7'yi U2'nin sağına, TB1'i U2 GND'sinin altına almak).

## KURAL GÜNCELLEMESİ (28 Kasım, kullanıcı)
- Kartta 1,5 mm'nin altında bakır YOK: kaplamanın en ince şeridi dahil (1,0 mm lazer + asitte zor).
- Atlama teli: TEK düz parça, en fazla 25 mm; hiçbir komponente değmez, altından ya da üstünden geçmez.

## 28 Kasım 13:00–15:30 — yeni kurallarla v8
- Araçlar: `telkural.py` (tel denetimi + `sil`), tamamla'da kıvrık tel kapalı (TEL_KIVRIK=1 ile açılır), 25 mm sınır, tam kutu kontrolü;
  kaplama varsayılan 1,5 mm; puanda kural dışı tel = bağlantısız; `yonlendir.py` KANAL (iki ped arası koridor); tamamla bakır A* sınırları
  CU_MAXD/CU_PAD/CU_STEPS/CU_MAXL; kutuphane LED_TERS (D2 K/A ped yer değişimi, varsayılan açık); pedbuyut bağlantı koruması; son_islem'e telped.
- 185x96'da en iyi: 4 bağlantısız (k8/s2, k10/w3). Yerleşim bu kurallarla sıkışık.
- 185x116 (g202u: üst kenar 20 mm yukarı, parçalar seyreltildi, ön panel aynı) + yerel tavlama (k8v/v3) + LED_TERS + RV3:1 saplaması (k11/l13)
  + J2.R–T bakır → v8: DRC 0/0/0, 14 tel / 128 mm (en uzun 15,8), 28 geçiş deliği, kaplama 1,5 mm.
- AÇIK: kart boyu kullanıcı onayı bekliyor (kutu/montaj delikleri). 185x96 için yerleşim çalışması sürmeli.

## v8 inceleme → v9 (28 Kasım 17:30–18:00)
- v8 inceleme: DÜZELTME GEREK. Güç katı GND'si iki telden geçiyor: T12 (U2.3/C2.2 adası ↔ TB1.2/C7.2 adası, V12 hattını aşar) ve T14 (TB2.2/D2.K adası ↔ TB1.2 adası, hoparlör + yolunu aşar).
- Topoloji: U2 üst kenarda, J2 alt kenarda; çıkış zinciri U2.4→C25→J2.T kartı ikiye böler. TB2 bu zincirin sağında kaldıkça hoparlör akımı (GND ya da +) bir telden geçmek zorunda. Bakırla çözüm yerleşim değişikliği ister.
- v9 = v8 + `guctel.py`: güç adalarını bağlayan GND telleri otomatik bulunur. Delik Ø3,2/1,3 (≥0,5 mm² kablo), tel 1,6 mm, her birine kurala uyan paralel ikinci tel eklenir. README'de "GÜÇ TELİ" olarak işaretlenir. J2 0,3 mm istisnası yalnız R–RN; secim.json'a son_kart eklendi; README ortak delik satırı koşullu.
- telkural: kalın telde boşluk tel genişliğiyle hesaplanıyor.
- k13 (çalışıyor): v8 yerleşiminde güç bölgesi yeniden tavlanıyor. GUC_GND (yerles: ağır MST; yonlendir: GND'nin yalnız bu pedleri, sınıf use_layer B.Cu). Başarı ölçütü: guctel güç teli sayısı 0.

## v9 inceleme → v10 (28 Kasım 18:00–18:40)
- v9 incelemesi: Ø3,2 güç deliklerinden üçü başka ağa 0,52–0,59 mm; "DRC 0 diyor ama ölçüm çelişiyor".
- KÖK NEDEN: `.kicad_dru`'daki `(constraint min_resolved_spokes (min 1))` geçersiz. KiCad dosyanın TAMAMINI sessizce yok sayıyordu (v1'den beri), DRC ağ sınıfının 0,3 mm boşluğunu kullanıyordu. Araçlar 0,8 mm'yi kendileri uyguladığı için v8'de yalnız 0,797 mm sınır kayıtları, J2.RN ve J2.S kenar kayıtları çıktı.
- Düzeltme: kural silindi. Jak çevresi kenar istisnası `A.intersectsCourtyard('J1'/'J2')` ile 0,5 mm; J2 RN istisnası "RN pedine değen her şey". DRU değişince test et: bilerek ihlal üret, DRC görüyor mu bak.
- `incelt.py`: 0,8'i birkaç mikron kaçıran izleri inceltir (≥1,5 kalır). `guctel.py`: iki ada arasında kartın her yerinde iki kalın tel arar (delik yasak alanları hariç); ikisi bulunursa eski ince tel silinir. `telno.py`: tel numaraları Eco1 katmanında, yalnız 06 PDF'inde.
- k13/k14 (güç GND'sini alt yüzde yönlendirme): başarısız. Freerouting B.Cu kısıtlı GND alt kümesini tamamlayamıyor, tam bağlı kart çıkmadı.

## v11 → v12 (28 Kasım 19:00–21:00) — v12 incelemesi GEÇTİ
- v11 incelemesi: T5 güç teli T17 yedeğiyle kesişiyordu. telkural'a tel–tel kesişmesi ve "başka telin deliğinin üstünden geçme" denetimi eklendi; güç telleri bu kuralla yeniden yerleştirildi.
- pcbnew SWIG: BOARD.Remove() sonrası aynı süreçte kart nesneleri bozuluyor (LoadBoard SwigPyObject döndürüyor). Silme işi alt süreçte yapılıyor (`guctel.py rm`); telno'da silme en sona alındı.
- v12: DRC 0/0/0 (gerçek 0,8 mm kuralıyla), 16 tel, 0 tel ihlali. İnceleme kararı GEÇTİ. Küçük bulgulardaki etiketler düzeltildi (her etiket kendi teline en yakın; doğrulandı).
- k15 (185×96, 16 tohum): en iyisi 4 açık bağlantı; 185×96'da hâlâ tam bağlı kart yok.
- Açık: 185×116'nın kutuya sığması ve MH1–3 delik konumları kullanıcı onayı bekliyor.

## 185×96 denemeleri — k16 + acik.py (2026-11-28)
- k16 (24 tohum): en iyi r4 bag 2, r7 bag 3. J2.R (C25-Pad2) hemen her denemede kopuk kalıyordu.
- `araclar/acik.py` yazıldı: bağlantısız uçları kapatır.
  - Önce kısa düz alt yüz izi dener (J2.R → J2.T jak gövdesinin altından iz olarak bağlanabiliyor; delik gövde yasak alanına giremediği için tel olamıyordu).
  - Sonra boşta kalan tel deliğini taşır, gerekirse pede alt yüz saplaması ekler.
  - Ped deliğine oturmuş tel deliğini (holes_co_located) pedin yanına taşır, olmazsa teli silip yeniden arar.
  - Son olarak tek düz tel arar (≤25 mm, iki delik, telkural + DRC'de yeni ihlal yok).
- r4: J2.R ve V12–C1 kapandı; R19–R20 teli R20 gövdesinin üstünden geçmeden kurulamıyor (bag 1, ihlal 0).
- r7: J2.R kapandı; RV2.2–RV3.3 (pot sırası, 23 mm, arada pot gövdeleri) ve GND adası açık.
- k17: acik.py k15/k16'nın bag≤5 denemelerine toplu uygulanıyor.
- k17 bellek darlığında Claude Code tarafından durduruldu (13 denemeden 9'u bitti). Bitenlerin hiçbiri tam bağlı değil.
  - En iyi: k16_r4, 0 ihlal / 1 bağlantısız. Sonra k16_r7, 0 ihlal / 2 bağlantısız.
  - Kalan denemeler: k16_r16, k15_q3, q6, q12.
  - Uyanık tutma (systemd-inhibit) de aynı anda durduruldu.

## GitHub arşivi (2026-11-28)
- `deney/` (~1,7 GB) git dışında kalıyor. Saklanmaya değer kısmı `../eski/v1-oto-deney-ozetleri/` klasörüne kopyalandı ve pushlandı:
  - 185×96 en iyi iki deneme: k16_r4 (0 ihlal / 1 bağlantısız) ve k16_r7 (0 / 2). Yalnız KiCad dosyaları, DRC, yerleşim, route; log ve ara kartlar yok.
  - Bütün turların `ozet.tsv` dosyaları (`ozetler/<tur>.tsv`) ve `guc_tohum.json`.
- Kök `README.md` güncellendi: v12 durumu, v1–v12 sürüm tablosu, klasörler, sıradaki adımlar.

## 29 Kasım 05:30– — gece akışı, 1. adım (v12-final)
Kurallar YAPILACAKLAR.md'de. Tüm yeni davranış `SABIT=1` ortam değişkeniyle açılıyor (eski sürümlerin araçları değişmedi).
- `kutuphane.py`: U1/TR1/D2 oval ped 1,6×3,6 (uzun kenar sıraya dik, delik 0,8), U2 2,6×3,4, J2.R 2,6×3,4.
- `kur.py`: V2/V3 güç sınıfında (2,5); ince sınıf yok. DRU: U2 kendi pedleri arası 0,7 (2,6×3,4 pedlerde çapraz boşluk ~0,76),
  J2 RN istisnası 0,1, jak çevresi kenar 0,2 (J2.S pedi zaten kenara 0,25).
- `islem.py ovalucu` (yeni): Freerouting oval/U2 pedlerine daraltarak (neckdown) bağlanır; ovalucu daralan kuyruğu siler / izi ped
  içine uzatır / gerekirse eksen yönünde ped ucuna giren yeni yol çizer. Neden: 2,0 mm iz oval pedin merkezine giderse komşu pede
  0,74 mm kalıyor; iz ped ucunda (merkezden ≥1,56 mm) bitmeli.
- `islem.py sabitle` (yeni, genislet2 yerine): her iz ağının sabit genişliğinde (güç 2,5 / sinyal 2,0; V2→U1.6 son parça 2,0).
- Teller yalnız yatay/dikey: tamamla (`hv_pairs`), guctel, acik; telkural çapraz teli ihlal sayar.
- tamamla'ya "bakır + tel" (iki yönlü bakır taşkını + tek yatay/dikey tel) eklendi.
- `sikistir.py`: v12 yerleşimini dikeyde sıkıştırır (yönler/sıra/X aynı, ön panel sabit). `v12f.sh`, `v12f_bitir.sh`, `v12f_turbitir.sh`.
- yonlendir `KACIS="REF:PIN:dx:dy"`: pinden sabit kaçış izi (U2.1/U2.2 sola).
- Son işlemde ped büyütme ve damla kapalı (oval ped ve tek genişlik kuralını bozarlar).
- DİKKAT: çalışan bir bash betiğini düzenlemek onu bozar; turlar betiğin kopyasından çalışıyor (deney/v12f/tN/run.sh).
- Sonuçlar (bitirmeden sonra): 185×100 ve altı 14–18 açık bağlantı; 108 mm 6; 112 mm 3; 116 mm 3. Sık kalan açıklar U2 çevresi
  (U2.1 girişi, U2.4 çıkışı, hoparlör çıkışı).

## 29 Kasım ~10:00 — devir notu (sonraki oturum buradan devam etsin)
- v12-final yayınlandı (commit 0c5fdc7). İnceleme 1 ve 2: DÜZELTME GEREK → düzeltildi. İnceleme 3 kota yüzünden yarım kaldı;
  yeniden: `SABIT=1 python3 araclar/inceleme.py calistir v12-final` (ONCEKI_RAPOR = deney/v12f/v12final_rapor2.md, pakette var).
- Denetimler: `araclar/ovalkontrol.py v12-final` (8 giriş 0 hata), `araclar/darserit.py v12-final` (8 sivri uç), telkural, DRC.
- Elle düzeltme araçları: elleiz.py (ağı verilen yollarla yeniden çiz, boşluk denetimli), izdentele.py (iz parçasını yatay/dikey tele çevir,
  GND kaplamasını birleştirmek için), guctel.py ek (kalın tel), acik.py rm (tel sil).
- Açık: C1 GND tek ince tel; kaplama sivri uçları.
- 2. adım: deney/adim2 (araclar/adim2.sh; bolge.json bölgeleri; K_RAY ray düzeni). En iyi s2/son_r2b (2 açık, 12 tel).
  Sonraki: K_RAY 2–3 ile daha çok tohum; ≤8 tel olmazsa YAPILACAKLAR madde 3 (başka yapımcıların düzenleri).

## 3. inceleme (v12-final) — GEÇTİ (commit 43e4b49)
- Bulgular küçük/not düzeyindeydi; düzeltildi: T14 ve T6 GÜÇ etiketleri taşındı, jak pedi kenar kuralı 0,1 → 0,2 mm.
- "J2 RN bosta pin" 0,1 mm istisnası artık yalnız RN ↔ Net-(C25-Pad2) (J2.R'nin ağı) için geçerli. Daraltınca hoparlör izinin RN'ye 0,198 mm olduğu görüldü; bu aynı ağ köprüsü, yani zararsız. DRC 0/0/0.
- README tutarlılığı düzeltildi (sivri uç istisnası, RN ~0,10 mm). Rapor: deney/v12f/v12final_rapor3.md.
- 1. adım KAPANDI. 2. adım: deney/adim2/s3 (K_RAY 2 ve 3, tohum 21–28) çalışıyor.

## 2. adım turları s3–s6 (2026-11-29 öğleden sonra)
| Tur | Değişiklik | En iyi | Not |
|---|---|---|---|
| s3 | K_RAY 2 ve 3, 8 tohum | k2a/k2d: 5 açık, 11–12 tel | r2b'yi (2 açık, 12 tel) geçen yok |
| s4 | yerleşim 120k tur, K_SIG 4/8 | a32: 4 açık, 10 tel | — |
| s5 | NET_W: çıkış/hoparlör ağlarına uzunluk ağırlığı | w46: 3 açık, 13 tel | C25.1 (çıkış) açığı kayboldu |
| s6 | + RV2.2→RV3.3 planlı tel koridoru (KACIS saplamaları, YASAK), iki tele kadar tamamlama | y53: 2 açık, 17 tel; y52: 3 açık, 11 tel | RV2 açığı kayboldu |

Gözlemler:
- RV2.2 → RV3.3 bağlantısı yapısal olarak en az bir tel istiyor (aradaki RV2.3/RV3.1/RV3.2 pinleri). s6'daki saplama + y = 111 koridoru bunu çözdü.
- Tellerin çoğu (7–11) GND adası birleştirme teli. 8 tel hedefinin asıl engeli, 2,0/2,5 mm sabit izlerin GND dolgusunu adalara bölmesi.
- Yeni araçlar:
  - islem.py `bakir_tel2`: BAKIR_TEL2=1 ile iki tele kadar bakır+tel araması.
  - yerles.py YASAK (parça giremez kutular).
  - yerles.py RAY_TERS (ray düzenini ters çevirir).
  - kur.py: jak kenarı 0,2; RN istisnası yalnız J2.R ağına.

## 3. aşama (YAPILACAKLAR madde 3): yapımcı topolojileri — deney/adim3
- T1 (Fender/Dumble tipi): GND barası üstte, beslemeler aşağıda sinyal tarafında (RAY_TERS=1, K_RAY 2 ve 4). Çalışıyor.
- T1 sonuç (adim3/t1): f63 ve g64 1 açık (U1.7 BYPASS kapalı kaldı), ama 14–19 tel. T1 açık sayısını düşürdü, teli düşürmedi.
- t2: T1 + U1 sabit oval kaçış (KACIS2: ped ucundan çok parçalı saplama; ROT_SABIT=U1). Dar iz 0'a indi. En iyiler u63/u71: 2 açık, 16 tel.
  - Bulgu: düz U1.1/U1.3 saplamaları U1.2 (GND) güneyinde 1,48 mm'lik dolgu boğazı bırakıyor (en az 1,5).
  - Bulgu: U1.6 /V2 saplaması bağlanamayınca temizleniyor.
- t3: U1.1/U1.3 saplamaları ~10° dışa açık, U1.6 saplaması 4,5 mm. Çalışıyor.
- islem.py: oval ped uçları (merkezden 1,6) tamamlama başlangıç noktası olarak eklendi.
- t3: v71 1 açık (U2-+), 0 ihlal, 20 tel. U2-+ ağında hiç iz kalmamış: C22.1–U2.1 arası 35 mm, R25/R26/R24 gövdeleri tel yolunu kapatıyor. Kapatılamadı.
- t4 (t3 ayarı, tohum 91–96): en iyi 2 açık / 20 tel. İyileşme yok.

### Değerlendirme (3. aşama, ~60 deneme sonrası)
- Tam bağlı 2. adım kartı yok. En iyi: 1 açık (f63, g64, v71), ama 14–20 tel.
- ≤8 tel hedefi bu yöntemle tutmuyor. Bağlantı iyileştikçe tel arttı. Tellerin çoğu GND adası birleştirme teli: sabit 2,0/2,5 izler tek yüzde dolguyu bölüyor.
- Kullanıcıya sunulan seçenekler:
  1. Tel hedefini gevşetmek (ör. ≤15).
  2. Kenarda GND çerçevesi topolojisi (sabit R25/U2 üst kenara yakın, zor).
  3. v12-final'de kalmak.
- Karar bekleniyor. Yeni tur başlatılmadı.

## Yeni aşamalar (2026-11-29, kullanıcı: "v12 kenarda dursun, yeni aşamalara devam")
v12-final commitli (43e4b49), dokunulmuyor. Yeni plan:
- 4. aşama: yöntemi değiştir. Şimdiye kadar GND yönlendirilmiyordu (NO_GND=1), kaplama sonradan adalara bölünüp tel ile yamanıyordu.
  - a1: GND de Freerouting ile izle yönlendirilir (NO_GND=0), geçişleri yönlendirici baştan planlar. deney/adim4/a1.
  - Olmazsa: önce GND ağacı + güç, sabitlenir; sinyaller ikinci geçişte (IKINCI=1).
  - Olmazsa: kenarda GND çerçevesi; U2/R25 üst kenar sabitliği gevşetilir (ön panel sabit kalır).
- 5. aşama: en iyi tam bağlı aday yeni klasöre (../eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/), DRC + telkural + bağımsız inceleme. Tel hedefi ≤8; ulaşılamazsa en az tel.
- 6. aşama: rapor (DURUM.md + klasör README).
- a1 sonuç (tohum 63/71/64): 5–6 açık, 11–13 tel. GND açıkları 1–3'e indi, ama Freerouting her birinde 7 bağlantıyı bitiremedi (tel maliyeti 750–1000 yüksek). a71'de bitirme adımında IndexError (segs[-1]) görüldü, aday yine üretildi.
- a1b: aynı, COSTS=8,15 (tel maliyeti düşük).
- a1b sonuç: b64 1 açık, 0 ihlal, 17 tel; b71 6 açık/13 tel; b63 6 açık/16 tel.
  - b64'ün açığı: U2.3 + C23.2 GND adası ana dolgudan kopuk (U2 izleri arasında kapalı; adaya geçiş deliği sığmıyor, sonradan tel eklenemiyor).
- a1c: b64 yerleşimi sabit, U2.3 → C23.2 → C6.2 GND yolu yönlendirmeden önce sabit 2,5 mm iz (YOL); FR tohumu 64/65/66.
  - yonlendir.py: YOL sıfır uzunluklu parçaları atlıyor. adim4/run.sh: YOL dışarıdan verilebilir.
- a1c sonuç: c64 1 açık (/V12: C2.1–R1.1 adası), 0 ihlal, 19 tel; c65 3 açık; c66 6 açık. U2 GND adası sorunu YOL ile çözüldü.
- c64 elle tamamlandı → **deney/adim4/aday_c64: DRC 0/0/0, telkural 0 ihlal, dar 0, 19 tel (232 mm)**. Yeni topolojide ilk tam bağlı kart.
  - /V12 köprüsü: B.Cu (163,45)→(163,41.5) + geçiş, dikey tel x=163 41.5→34.5, geçiş + B.Cu →(167.13,34.5).
  - Köprünün yolundaki çapraz GND izi (160.1,37.34)→(171.98,49.22)→(178.5,42.7) silindi; GND dolgu üzerinden bağlı kalıyor.
  - RV2.2'nin iki paralel telinden 25 mm'lik olanı gereksizdi, silindi (20 → 19 tel).
  - Tel dağılımı: GND 4, geri kalanı sinyal geçişi (NO_GND=0 ile GND telleri 7–11'den 4'e indi).
  - araclar/ikinci.sh: TOP dışarıdan verilebilir (TOP=1 ile ikinci geçiş tel de önerebiliyor).
- a2: aynı ayar (NO_GND=0, COSTS 8,15), yeni yerleşim tohumları 81–86.

## Gece planı (2026-11-30 01:05, kullanıcı: "hepsini değerlendir, uygun parçaları atlama gibi kullan")
1. a2 (NO_GND=0, tohum 81–86) bitince en iyileri elle tamamla (aday_c64 yöntemi).
2. Şematik yerleşim denemesi: parçalar şematik konumlarından ölçeklenir, ön panel sabit, aynı yönlendirme → kaç tel çıkıyor (kullanıcının sorusu: "şematiği kopyala-yapıştır").
3. Parçayı atlama gibi kullanmak: eksenel direnç/diyot/film kondansatörün iki bacağı arasından (gövde altından) alt yüz izi geçirmek. Gerekirse eksenel parçaların bacak aralığı büyütülür (10,16 → 12,7/15,24 mm; ayak deseni değişir, şematik ve malzeme listesi aynı). Yerleşimde "köprü parça" gibi kullanılacak.
4. En iyi tam bağlı aday → ../eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/ (deney dışı, commitli) + bağımsız inceleme.
5. Sabah raporu DURUM.md'de.
Uyku engeli: claude-gece2, 10 saat (01:05'ten itibaren).
- sema (01:10): şematik konumları ölçeklenerek yerleşim (deney/adim4/sema/sema_yer.json; ön panel/U2/R25/MH sabit, dönüşler v12f'den), K_BOLGE=0, az tavlama (15k/30k tur). e1, e2, e3.
- kur.py R_ARALIK: eksenel dirençlerin bacak aralığı (ör. 15,24 mm); pad 2 kaydırılır, gövde çizimi ortalanır. Ayak deseni adı P10.16 kalıyor (yalnız ad).
- r15: a1b ayarı + R_ARALIK=15.24 (tohum 63/64/71); sema bitince başlar.
- a2 sonuç: d81 1 açık (U2-+: C22.1–U2.1, 38 mm), 17 tel; d86 3 açık; diğerleri 4–6 açık. İkinci geçiş (ikinci.sh TOP=1) d81'de U2-+ için yol bulamadı.
  - U2-+ ağı tekrar eden sorun (t3 v71, a2 d81). r15'te NET_W'ye Net-(U2-+)=15, Net-(U2--)=8 eklendi (C22 U2'ye yakın dursun).
- **sema sonuç (şematik kopyala-yapıştır): e1 16 açık/13 tel, e2 16 açık/11 tel, e3 12 açık/20 tel.** Beklendiği gibi en kötü sonuç: GND/besleme etiketleri ve bacak sırası şematikte görünmüyor, kartta kesişmeye dönüşüyor.
- r15 sonuç (R_ARALIK=15,24): r63 3 açık/13 tel, r64 4 açık/12 tel, r71 8 açık/9 tel. Aynı tohumlu a1b'ye göre tel 3–4 az. Üçünde de GND dolgu adası açığı.
- r15b (02:55): r15 + U2.3 için 7 mm sabit GND kaçışı (KACIS U2:3:0:7) ve önüne YASAK kutusu; tohum 81–86. run.sh KACIS dışarıdan verilebilir.
- r15b sonuç (U2.3 kaçışı + YASAK): 4–7 açık, 11–17 tel. Daha kötü (U2-- kaçışı her birinde açık). Bu yol bırakıldı.
- **../eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/ (commit 48e03e1): aday_c64 + elle düzeltmeler** → DRC 0/0/0, telkural 0, ovalkontrol 16 giriş 0 hata, en ince iz 2,0, 19 tel / 232 mm.
  - Oval pedlere giren GND izleri silindi (dolgu bağlıyor); 1,6 mm GND kırıntıları silindi.
  - U1.5 (C14) kuzey dalı x=96'dan saplama köşesine; U1.8 kuzey ucundan 1,5 mm dik çıkış; D2.2 güney ucundan aşağı, y=123,9 boyunca, x=197,43 dikeye.
  - darserit: 9 küçük bölge (en büyüğü C8 pedleri arası 2,5 mm²).
  - İnceleme: araclar/BRIF_v13.md (2. adım ses/parazit maddeleri ÖNEMLİ), inceleme.py BRIF env. claude -p çalışıyor.
- r15c (04:50): r15 ayarı, tohum 91–96.
- **v13 inceleme 1: DÜZELTME GEREK** (kritik yok). Rapor: ../eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/inceleme/RAPOR.md.
  - Yerleşimden gelenler (ÖNEMLİ): TDA2003 çevresi dağınık (C22/R24/C21, R25/R26/C23, R27/C24 U2'den 25–45 mm), GND yıldız değil, hoparlör gidiş-dönüş ayrık (~600 mm² döngü), giriş katı (Q1-G 45 mm, C12–U1.7 55 mm) uzun, 19 tel.
  - Yayın adımları atlanmıştı (yayinla.sh: etiket.py G/S/D, telno.py) → README Q1/GÜÇ teli metni karta uymuyor. Sonraki yayında yayinla.sh kullanılacak.
  - Güç/hoparlör telleri zil teli (T3, T4) → yeni araclar/gucteli.py: güç ağı tellerinde delik 3,2/1,3, tel 1,6; DRC bozulursa geri alır (v13 denemesinde 5 telin 2'si sığdı).
  - Ana GND dönüşü 2,0 mm izler (NO_GND=0 GND'yi 2,0 sınıfında yönlendiriyor) → GND güç pedleri arası 2,5 gerekli.
  - Küçükler: mükerrer izler, F1.2–/V12 0,80 mm.
- n1 (05:00): r15 ayarı + yerleşimde kritik küçük sinyal ağlarına yüksek ağırlık (U2± 20/15, C23/C24 15, Q1-G 12, J1-T 10, U1-BYPASS 12, C21 8, Q1-D 6) → inceleyicinin "parçaları U2/Q1/U1 dibine al" önerisi.
- n1 sonuç: n71 3 açık/16 tel, n63 4 açık/12 tel, n64 6 açık/13 tel. r15c: q93 2 açık/21 tel, q92 5/11, q91 6/13. Tekrarlayan açıklar: U2-- kaçışı, U1-BYPASS (C12). İkinci geçiş n71'de yol bulamadı.
- **v13 güncellendi (commit c7c039d)**: mükerrer 6 iz, ana GND TB1.2→C7.2 ve U2.3→C6.2 2,5 mm (TB1→TB2 zincirinde sığmayan 3 parça 2,0), T3 hoparlör ve T16 V12 GÜÇ TELİ, yayinla.sh ile (Q1 G/S/D, tel numaraları). DRC 0/0/0, telkural 0, ovalkontrol 0. 2. inceleme çalışıyor.
- n2 (05:15): n1 ayarı, tohum 81–86.
- **v13 inceleme 2: DÜZELTME GEREK** (deney/adim4/v13_rapor2.md). Düzelenler: Q1 G/S/D, T3 hoparlör GÜÇ TELİ, TB1→C7 GND 2,5.
  - YENİ ÖNEMLİ: TDA2003 toprağı (U2.3/C6.2/C23.2) ana dönüşe (C7.2/TB1.2) /V12 hattı yüzünden kısa yoldan bağlı değil (~110–140 mm dolaşıyor). Kurala uygun tek tel köprü yok (adaylar C6/C7 pedi üstünden geçiyor). → güç bölümü yeniden yerleşmeli.
  - Benim hatam: TB1→TB2 zincirini 2,5 yapan parçalar DRC yüzünden geri alınmıştı, README "sığanlar 2,5" diyordu → README düzeltildi. T16 değil T4 kalın olmalıydı (T4 sığmadı) → README'ye yazıldı.
- **Güç bölümü analizi (gündüz kullanıcıyla):** U2 pinlerinin çevre sırası 1(+IN) 3(GND) 5(V12) 4(OUT) 2(−IN). Hoparlör döngüsü OUT→C25→hoparlör→GND, V12'yi ya içine alır ya da keser:
  - V12 kaynağı (TB1, F1, P4/P5, D1, C7.1) hoparlör döngüsünün İÇİNE konursa kesişme yok, ama gidiş-dönüş yan yana olamaz (döngü büyük).
  - Gidiş-dönüş yan yana (küçük döngü) istenirse V12 ya da hoparlör dönüşü bir kez kesişir → 1 kalın GÜÇ TELİ gerekir.
  - Önerim: U2 altında dikey GND omurgası (U2.3 → C6.2/C23.2 → C7.2 → TB1.2, 2,5 mm), V12 omurganın doğusunda, hoparlör gidiş-dönüşü doğu kenarda yan yana, dönüş omurgaya 1 kalın telle. Bu, güç bölümünün elle yerleştirilmesini gerektiriyor (tavlama bunu bulmuyor).
- g1 (06:05): güç bölümü ELLE + kalanı tavlama. Sabit: C23 [182.12,27.5,0], C6 [190.62,35,180], C7 [190.62,44.5,180], D1 [190.62,55,0], P5/P4 doğuda, F1 [194,76,0], TB1 [191,88,0], TB2 [198,108,0], C25 [207,20,-90], C1 [205,42,180] (deney/adim4/g1/g1_yer.json).
  - YOL ile sabit 2,5 mm: GND omurgası x=185,62 (U2.3→C23.2→C6.2→C7.2→(185,62;93)→TB1.2) ve V12 sütunu x=190,62 (U2.5→C6.1→C7.1→D1.1).
  - Besleme zinciri TB1.1→F1→P4/P5→D1 tamamen omurganın doğusunda (kesişme yok). Hoparlör gidiş ve dönüş doğu şeridinde yan yana olabilir.
  - run.sh: SABITLER ve EXTRA_STUBS dışarıdan verilebilir.
- n2 sonuç: m81 1 açık/13 tel/0 ihlal; m86 3/15; m84 4/18; m85 4/14; m82 5/18; m83 10/15.
  - m81 açığı U2.2 (U2--): U2± izleri silinip ikinci geçişle (TOP=1) yeniden yönlendirildi → telsiz kapandı. Sonra oval/GND düzeltmeleri (v13 yöntemi).
- **../eski/v1.14.0_oto-v14_son-oto-aday_2026-11-30/ (commit, 07:10): m81 → DRC 0/0/0, telkural 0, ovalkontrol 0, en ince 2,0, 13 tel.** darserit 4 bölge. Hoparlör teli GÜÇ TELİ deliğine sığmadı. İnceleme çalışıyor (ONCEKI_RAPOR = v13 2. rapor, kontrol listesi olarak).
- g1 sonuç: montaj delikleri (MH2, MH5) C25 ve F1 ile çakıştı (benim hatam) → 8–12 açık. g2: C25 [200,24,-90], F1 [194,70,0], P4 [204,62.5], P5 [210,60.5] ile yeniden (çalışıyor).
- v14 incelemesi 1. deneme: claude -p 5 saatlik kullanım sınırına takıldı (rapor boş). 09:11'de yeniden başlatıldı.
- g2 sonuç (elle güç bölümü, düzeltilmiş): h63 5 açık/3 ihlal, h71 9 açık, h64 11 açık. Elle sabit güç bölümü + tavlama bu hâliyle işe yaramadı; omurga/V12 sabit yolları kalan yönlendirmeyi sıkıştırıyor.
- 09:15 kullanıcı: işlemler sonlandırıldı. v14 incelemesi yarıda kesildi (rapor yok). Sonraki adım: güç bölümü ve TDA2003 çevresi kullanıcıyla ELLE tasarlanacak (yukarıdaki güç bölümü analizi ve g1 sabit konumları başlangıç olabilir). Uyku engeli kapatıldı.

## 2026-11-30 gündüz — yön değişikliği
Kullanıcı: bundan sonra Claude yalnız şematiği yeni boş bir karta aktaracak; yerleşim ve yönlendirmeyi kullanıcı tamamen kendisi yapacak. Otomatik akış (tavlama, Freerouting, gece turları) durduruldu. Ayrıntı ve kenarda tutulan fikirler (parçayı atlama gibi kullanmak, şematik kopyala-yapıştır, güç bölümü önerisi): YAPILACAKLAR.md "EN GÜNCEL" bölümü.

## 2026-11-30 – 12-02 — elle tasarım
Ayrıntılı zaman çizelgesi `DONUM_NOKTALARI.md` E bölümünde: E1 boş kart (v2.0.0) → E2 kullanıcının yerleşimi (v2.1.0) → E3/E4 vida delikleri, sıkıştırma (v2.2.0/v2.3.0) → E5 Claude'un sağ blok önerisi (v2.3.1, v15 BIRAK) → E6 kullanıcının elle yolları (v2.4.0) → 0212b gündüz düzeltmesi (v2.4.3) → **E7 kullanıcının son el çizimi, 0 Ω atlamalar R32/R33 (v2.5.0, flaş)**.

## 2026-12-03 — inceleme, ortak model, puanlama, düzen
- 00:13 v2.5.1 (0312d): E7'nin bağımsız raporuna göre düzeltmeler. 00:39 **v2.6.0 = E8** (0312e): + inceleyicinin toprak önerisi (C6 U2 yanına, W1–W3 GND telleri). İnceleyici ONAY.
- 1. bağımsız puanlama (13 kart, kriterli): E8 73,9 · v12-final 67,2 · E7 65,5 (`degerlendirme/PUANLAMA_2026-12-03.md`).
- Kör puanlama (kart adları gizli, kriter yok, Falcon 2 40 W lazer): E8 82,4 · E7 79,8 · v7 69,1 … v12-final 61,8 (`degerlendirme/KOR_PUANLAMA_2026-12-03.md`).
- İki puanlamanın ortak bulguları: v1.4.0–v1.7.0 "DRC 0" sahte ("Termal kol"); E7'de C6 U2'den 62 mm; E8'de pot altı izler kenara 0,2 mm, W1–W3 yalnız Eco1'de.
- Flaş doğrulandı: sandisk `dumble_kart_2026-12-02/` = E7 (sha256 `57acd4b4`).
- Yeniden adlandırma (v0/v1/v2 sürüm numaraları, `SURUM_NOTU.txt`), kopyalar `../guncel/`, geri alma `geri_al_adlandirma_2026-12-03.sh`.
- Düzen 2: ana şematik `v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/`, eski kartlar `v0.x_…`, yeni `guncel/` = en güncel kart kopyaları, `simulasyonlar-microcap/`, `parca-gorselleri/`, adsız otomatik denemeler `deney/v1-oto-akis-denemeleri_2026-11-27_12-01/` (kayıt `DUZEN2_2026-12-03.md`).
