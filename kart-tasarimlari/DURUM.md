# Kart v6 çalışma durumu (gece otomasyonu)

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
