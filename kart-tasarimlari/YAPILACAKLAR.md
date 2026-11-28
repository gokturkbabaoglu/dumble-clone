# Yapılacaklar — kullanıcı kararları (2026-11-28)

Henüz başlanmadı. Kullanıcı "başla" deyince sırayla yapılacak. Sormadan önce bu liste kullanıcıya yeniden gösterilip değerlendirmesi istenecek.

## Değişmeyen kurallar
- Şematik ve alışveriş listesi KESİNLİKLE değişmez.
- Tek yüz B.Cu (lazer + asit). Bakır 1,5 mm'nin altına inmez. Boşluk ≥0,8 mm, tercihen 1 mm.
- Teller: en fazla 25 mm, tek düz parça, hiçbir parçanın altından ya da üstünden geçmez.
- Ön panel (jaklar, potlar) olabildiğince sabit.

## 1. adım — v12 final
v12'nin üzerinde çalışılacak, yeni kart kurulmayacak. Sonuç `v12-final/` klasörüne kaydedilecek.
- [ ] **Küçültme:** kart olabildiğince derli toplu ve küçük olacak; mümkünse 185×96'nın da altına inilecek.
- [ ] **Sabit iz genişliği:** sinyal izleri 2,0 mm, güç izleri 2,5 mm. Her iz baştan sona tek genişlikte olacak (1,98 / 1,8 / 1,5'e inen "boğum" yerler kalmayacak).
- [ ] **Pedler:** her lehim pedi bağlandığı izden kalın olacak. Delerken zorlamayacak kadar büyük olacak. Opamp gibi pinleri sık yerlerde sığabilecek en büyük ped kullanılacak.
- [ ] **Teller:** yalnız yatay ya da dikey olacak, çapraz tel kalmayacak.
- [ ] **Yazı/logo:** GND bakırında bir yer tutucu bırakılacak, sonradan kolayca değiştirilebilecek. Metne kullanıcı sonra karar verecek (adı, tanıtıcı bir metin, "I am not dead yet", "If you can read this you have voided your warranty" vb.).

## 2. adım — derli toplu yeni sürüm
Kullanıcı isterse "önceki tarzda devam" diyerek 1. adımın sonucuna dönülebilir; o sonuç commitlenmiş olmalı.
- [ ] Şematik topolojisi (bağlantılar) bozulmadan karmaşa azaltılacak. İstenirse şematik görünümü yerine daha derli toplu bir yerleşim kullanılacak.
- [ ] **Düzen:** hazır amfi kartlarına benzer bir sinyal akışı: giriş → ön katlar → ton → çıkış katı, güç ayrı bir bölgede.
- [ ] **Teller:** sayıları olabildiğince azaltılacak.
- [ ] **Ses kalitesi / parazit:**
  - Hassas sinyal yollarını güç ve hoparlör yollarından uzak tutmak.
  - Gidiş ve dönüş yollarını (örneğin hoparlör) yan yana götürmek.
  - GND yıldız ya da kat kat bağlansın; büyük akım dönüşleri ayrı yoldan gitsin.
  - Girişleri kısa tutmak.
  - Gereken bütün önlemleri almak.

## Açık konular
- v12 185×116 mm; v12 final küçültmeyle bu çözülecek.
- 185×96 denemeleri (k17) bellek darlığı yüzünden yarıda kaldı. En iyisi k16_r4: 0 ihlal, 1 bağlantısız uç (`DURUM.md`).
