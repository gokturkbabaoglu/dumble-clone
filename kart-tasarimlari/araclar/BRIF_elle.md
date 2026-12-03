# İnceleme brifi — 12 V gitar amfisi, tek yüzlü ev yapımı kart, KULLANICININ ELLE ÇİZİMİ (02.12)

Türkçe yaz. Sen bu kartı tasarlayan/çizen oturumlardan BAĞIMSIZSIN; kimsenin iddiasına güvenme, dosyalardan doğrula.
Bu klasördeki dosyaları oku. Asıl kart dosyalarını DEĞİŞTİRME. Ölçüm için python3 (pcbnew modülü kurulu) ve kicad-cli
kullanabilirsin; yardımcı betikleri ve deneme kopyalarını yalnız `calisma/` alt klasörüne yaz.
Kullanıcı raporu bu terminalde okuyacak; raporu ayrıca `RAPOR.md` olarak bu klasöre kaydet.

## Kart ne yapar
BF245B JFET giriş katı (Q1) → LM386 (U1) → ISF ton yığını → Volume (RV3) → TDA2003 (U2) güç katı → 4 Ω hoparlör (TB2) / PJ-324M kulaklık (J2).
12 V / 2 A adaptör → TB1 → F1 sigorta → güç anahtarı (P4/P5 kablo pedleri, anahtar ön panelde) → D1 1N5822 → V12. V2/V3 ön katların RC süzgeçli beslemeleri.
Şema (`amfi_yeni.kicad_sch`, `sema.pdf`, `netlist.net`) değişmez; kart şemaya uymalı.

## Durum
Parçaları ve yolları KULLANICI elle yerleştirip çizdi (`amfi_yeni.kicad_pcb`, 02.12 00:05 kaydı). Ancak:
- Kullanıcının çizdiği 172 iz parçasının hepsi yanlışlıkla **F.Cu katmanında ve 0,2 mm** (KiCad varsayılanı). Hedef: hepsi **B.Cu**, kurala uygun kalınlıkta.
- KiCad ratsnest'e göre 4 sinyal bağlantısı + 1 GND adası açık görünüyor (izler F.Cu'da olduğu için alt yüzdeki GND kaplamasını henüz kesmiyorlar).
- `drc_altyuz_kalin.json`: aynı izler B.Cu'ya alınıp 2,0 mm (güç ağları 2,5 mm) yapılınca alınan DRC (bilgi amaçlı; kart dosyası değişmedi).
- MH1–MH5 vida delikleri, çerçeve (178 × 97,7 mm) ve alt yüz GND kaplaması tasarım oturumunca eklendi. Kullanıcı sonradan bazı parçaları kaydırdı (ör. F1).

## Üretim yöntemi ve kurallar (kullanıcının kuralları — öncelikli)
- Tek yüz: bakır yalnız alt yüzde (B.Cu). Delikler kaplamasız. Lazerle boya yakma + asit.
- Üst yüzdeki (F.Cu) izler bakır DEĞİL, **atlama telidir** (iki ucu delik). Her tel TEK düz parça, YATAY ya da DİKEY, ≤ 25 mm;
  hiçbir parçaya değmez, altından/üstünden geçmez; teller kesişmez. Tel sayısı az olsun.
- İz genişliği: güç 2,5 mm (V12, V2, V3, besleme girişi TB1→F1→P4/P5→D1, TDA2003 çıkışı → C25 → J2/TB2 hoparlör, ana GND dönüşü);
  diğer her şey 2,0 mm. **1,5 mm altında bakır YOK** (GND kaplamasının en dar şeridi dahil). Mümkünse bir iz baştan sona tek genişlik.
- Boşluk ≥ 0,8 mm (tercihen 1 mm). Kenar ≥ 1 mm (jak çevresi istisnası). Kurallar `amfi_yeni.kicad_dru` içinde.
- Pedler izden kalın olsun; 2,54 mm aralıklı parçalarda (U1 DIP-8, TR1, D2) oval ped.
- Anahtar bölgeleri (SW1 ve güç anahtarı gövdesi, ön kenardan 25 mm) yalnız ÜST yüzde yasak; alt yüzde iz ve kaplama serbest.
- Ön panel parçaları (J1, RV4, RV1, RV2, RV3, J2, D2) ve P1–P5 kablo pedleri sabit. Kart kenarı ≤ 190 mm.
- Kullanıcı yerleşimini ve çizimini korumak istiyor: **çok fazla oynamadan** düzeltme arıyor.

## Doğrulaman gereken iddialar (tasarım oturumunun iddiaları — kendin ölç, doğru/yanlış de)
1. U1 (LM386, 2,54 mm aralık, ped genişliği 1,6 mm): ortadaki bacaklara 2,0 mm iz girerse komşu pede boşluk 2,54−0,8−1,0 = 0,74 mm < 0,8 kalır;
   yani 2,0 mm iz U1'in iç bacaklarına kurala uygun giremez, son birkaç mm 1,5 mm olmalı. (Ped ölçülerini `pedler.tsv`'den doğrula.)
2. MH5 vida deliği ile F1 sigorta yuvasının courtyard'ı çakışıyor.
3. İzler B.Cu'ya alınıp kalınlaştırılınca ~48 boşluk/kısa devre ihlali ve ~7 kopuk GND pedi çıkıyor (`drc_altyuz_kalin.json`).

## Görev (her detayıyla)
1. **Yolların kalınlaştırılması:** Kullanıcının her yolu (ağ ağ) B.Cu'da kurala uygun kalınlıkta aynı güzergâhtan geçebilir mi?
   Geçemeyenler için: hangi iz, nerede (koordinat), neye çarpıyor, nasıl çözülür — izi hangi tarafa/nereden almalı.
2. **Parça değişiklikleri:** Çok fazla oynamadan daha temiz bir sonuç için hangi parçalar ne kadar, hangi yöne kaydırılmalı ya da döndürülmeli?
   Her öneri için parça ref + şimdiki konum + önerilen konum/yön + neyi çözdüğü. Büyük yeniden düzen önerme; gerekiyorsa gerekçesiyle ayrıca yaz.
3. **Açık bağlantılar ve GND adaları:** Her biri için çözüm: iz güzergâhı ya da kurala uygun atlama teli (uçları, yönü, uzunluğu).
4. **Ses/parazit:** hassas giriş yolu (J1→R5→Q1→…) güç/hoparlör yollarından uzak mı, hoparlör gidiş-dönüş, GND dönüşleri, U1/U2 dekuplaj.
5. Şema eşliği, pin/kutup kontrolü (LM386, TDA2003, BF245B, elektrolitikler, D1, D2) — kısa.

## Çıktı biçimi
0. **Özet karar:** Bu çizim az değişiklikle bitirilebilir mi? Tahmini tel sayısı. (5–8 satır)
1. Kalınlaştırma tablosu: Ağ | Sorun yeri (x,y) | Çarptığı şey | Çözüm
2. Parça önerileri tablosu: Ref | Şimdi (x,y,yön) | Öneri | Gerekçe/çözdüğü
3. Açıklar/GND adaları tablosu: Bağlantı | Çözüm (iz/tel, uçlar, uzunluk)
4. İddiaların doğrulaması (1–3): DOĞRU / YANLIŞ + ölçüm
5. Ses/parazit bulguları
6. Uygulama sırası: kullanıcı KiCad'de hangi sırayla ne yapmalı (adım adım)
Her bulgu için kanıt (dosya + ref/koordinat). Doğrulayamadığını ayrı yaz.
