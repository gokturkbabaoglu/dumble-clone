# Yapılacaklar — kullanıcı kararları (2026-11-28, güncelleme 2026-11-29)

Henüz başlanmadı. Kullanıcı "başla" deyince sırayla yapılacak. Sormadan önce bu liste kullanıcıya yeniden gösterilip değerlendirmesi istenecek.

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
v12'den yola çıkılır: parçalar elle birbirine yaklaştırılır, **yönleri (dönüşleri) aynı kalır**, sıraları ve genel düzen korunur; kartın kısa kenarı olabildiğince kısaltılır. Bu yolla olmazsa bilinen yöntemle (otomatik yerleşim/tavlama) yapılır. Sonuç `v12-final/` klasörüne kaydedilecek.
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
1. 1. adım: birkaç küçültme denemesi; daha fazla küçülmeyeceği görülünce sonuç `v12-final/` klasörüne konur, commitlenir, bağımsız `claude -p` incelemesinden geçirilir.
2. İnceleme raporu değerlendirilir, sonra 2. adımdaki sinyal akışlı topoloji denenir.
3. 2. adımda birkaç denemeden sonra beklenen verim alınmazsa farklı amfi yapımcılarının kart düzenleri (topolojileri) örnek alınarak denenir.
4. Bilgisayar sabaha kadar açık; uyku engeli systemd-inhibit ile. Her sürüm ayrı klasörde ve commitli olur, sabah rapor hazır olur.

Logo/yazı kapsam dışı, en sona bırakıldı.
