# İnceleme brifi — 12 V gitar amfisi, tek yüzlü ev yapımı kart (v6 serisi)

Türkçe yaz. Sen bu kartı tasarlayan oturumdan BAĞIMSIZSIN; tasarımcının iddialarına güvenme, dosyalardan doğrula.
Yalnız bu klasördeki dosyaları oku. Hiçbir dosyayı değiştirme.

## Kart ne yapar
BF245B JFET giriş katı → LM386 (U1) → ISF ton yığını → Volume → TDA2003 (U2) güç katı → 4 Ω hoparlör / PJ-324M kulaklık.
12 V / 2 A adaptör → TB1 → F1 sigorta → güç anahtarı (P4/P5 kablo pedleri) → D1 1N5822 → V12.
Şema (`amfi_yeni.kicad_sch`, `sema.pdf`, `netlist.net`) DEĞİŞTİRİLMEMİŞ olmalı; kart şemaya uymalı.

## Üretim yöntemi ve kurallar (kullanıcının kuralları — öncelikli; v12-final, 29 Kasım güncellemesi)
- Tek yüz: bakır yalnız alt yüzde (B.Cu). Delikler kaplamasız. Lazerle boya yakma + asit (`ev-baskisi/01-...LAZER-negatif-aynali`).
- Üst yüzdeki (F.Cu) izler bakır DEĞİL, **atlama telidir**. İki ucu geçiş deliği (ya da parça pedinin deliği).
  Kural: her tel **TEK düz parça, yalnız YATAY ya da DİKEY** (çapraz tel yasak), en fazla 25 mm; hiçbir komponente
  (gövde + pedler + bacaklar) değmez, altından/üstünden geçmez; teller birbirini kesmez, başka telin deliğinin üstünden geçmez.
- **Sabit iz genişliği, boğum yok** (her iz baştan sona tek genişlik): güç izleri 2,5 mm = V12, V2, V3, besleme girişi
  (TB1→F1→P4/P5 anahtar→D1), TDA2003 çıkışı → C25 → hoparlör (J2/TB2), ana GND dönüşü. Geri kalan her şey 2,0 mm.
  İstisnalar: V2'nin U1.6'ya giren son kısa parçası 2,0 mm; TDA2003 geri besleme kolu U2.4→R25 2,0 mm (tasarımcının yorumu:
  hoparlör yolu değil, akımı ihmal edilir — bunu da değerlendir). 1,5 mm altında bakır YOK (GND kaplamasının en dar şeridi dahil).
- Boşluk ≥ 0,8 mm (tercihen 1 mm). Kenar ≥ 1 mm (jak çevresi istisnası). Halka ≥ 0,35 mm.
- **Pedler:** her lehim pedi bağlandığı izden kalın. İstisna 2,54 mm aralıklı parçalar (U1 DIP-8, TR1 trimer, D2 LED):
  **oval ped 1,6×3,6 mm**, uzun kenarı bacak sırasına dik; iz 2,0 mm kalır ve pede **uzun ucundan** girer
  (iz ucu ped ucunda biter), pinler arasından iz geçmez, pedler arası ≥ 0,8 mm. TDA2003 pedi 2,6×3,4 mm.
- Ana GND dönüş yolu (TB1.2 ↔ U2.3 ↔ C7/C25 ↔ TB2.2) kalın olmalı (kaplamada ≥ 2,5 mm ya da GÜÇ TELİ kalın kablo).
- Bilinen bilinçli istisnalar (gerekçeleri README'de): J2 R–RN < 0,8 mm (RN boşta), jak çevresi kenar 0,2 mm,
  U2 kendi pedleri arası 0,7 mm (2,6×3,4 pedde çapraz komşu ~0,76 mm).
- Ayak izi ADLARI şemayla eşleşsin diye korunmuş, bazılarının geometrisi değişmiş (açıklamalarda "v6:" notu).
- Ön panel sırası değişmemeli: J1, RV4, RV1, SW1(kablo), RV2, RV3, J2, D2(LED), güç anahtarı(kablo).
- Logo/yazı bu sürümde kapsam dışı.
- **v15 = elle yerleşim adayı (kullanıcı yerleştirdi, otomatik akış yönlendirdi):** Parçaları kullanıcı kendisi dizdi; sağ blok
  (TDA2003 + güç girişi) tasarımcı tarafından kesişme azaltmak için yeniden dizildi; sonra eski otomatik akış (Freerouting + oval giriş +
  düz tel bulucu + GND kaplama) bir kopya üzerinde çalıştırıldı. Kart 186,5 × 88,5 mm (v12-final 185 × 116,5; tam bağlı, 17 tel, GEÇTİ).
  **Bu aday TAM BAĞLI DEĞİL**: tasarımcı 11 açık bağlantı (1'i GND adası) ve 9 tel beyan ediyor. Anahtar bölgeleri (SW1 ve güç anahtarı
  gövdesi, panelden 25 mm) yalnız üst yüzde yasak, alt yüzde yol serbest (kullanıcı kararı).
  **JP1 bu kopyada kullanıcının kararıyla kaldırıldı** (J1.TN doğrudan GND; jak tip–TN kısa devre anahtarı ölçüldü). Şema dosyası bu
  yüzden yalnız bu kopyada değişik; bunu hata sayma, ama JP1 kaldırılmasının devreye etkisini kısaca değerlendir.
  **ASIL SORU (zorunlu, raporun en başında cevapla):** Bu yerleşimle devam etmek mantıklı mı? Açık bağlantılar kurallara uyan
  (tek düz, yatay/dikey, ≤25 mm, parçaya değmeyen) birkaç tel ya da küçük yerleşim değişikliğiyle kapanabilir mi, yoksa yerleşimin
  yapısı gereği (ör. sinyal/güç yollarının kesişmesi) çok tel ya da büyük yeniden düzen mi gerekir? Her açık bağlantı için
  "kapanabilir mi, nasıl, kaç tel" tahmini ver. Sonuçta **DEVAM / KOŞULLU DEVAM / BIRAK (v12-final'e dön)** önerisinden birini yaz.
  Ses/parazit önlemleri de ZORUNLU kontrol: hassas sinyal yolları güç ve hoparlör yollarından uzak mı; hoparlör gidiş-dönüş yan yana mı;
  GND dönüşleri; girişler kısa mı.

## Dosyalar
- `pedler.tsv`: her ped: ref, değer, ayak izi, ped no, ağ, konum, delik, ped boyu
- `ag_iz_genislikleri.tsv`: ağ bazında iz genişliği; `istatistik.json`: dağılım, tel listesi (F.Cu = tel)
- `drc.json`: KiCad DRC (+ şema eşliği), `erc.json`: ERC
- `amfi_yeni.kicad_pcb`, `amfi_yeni.kicad_dru`, `amfi_yeni.pretty/` (ayak izleri, KiCad S-ifadesi)
- `alt_bakir_ustten.png`, `yerlesim_ustten.png`, `hepsi_ustten.png`, `onizleme.png`: görseller (oku, bak)
- `ev-baskisi/`: baskı dosyaları; `parca-gorselleri/`: jak, anahtar, soğutucu ölçü çizimleri
- `ONCEKI_RAPOR.md` (varsa): bir önceki sürümün inceleme raporu; `README.md`: sürüm notları

## Görev — MANUEL test et (tablolardan, dosyalardan elle kontrol)
A. **Düzeltmeler** (ONCEKI_RAPOR varsa): önceki bulgular gerçekten düzeltilmiş mi?
B. **Baştan tam kontrol**:
   1. Netlist ↔ kart: her parçanın her pedi netlist'teki ağda mı? (`netlist.net` ile `pedler.tsv` karşılaştır; en az
      U1, U2, Q1, J1, J2, RV1–RV4, D1, D2, C1, C7, C25, TB1, TB2, F1 tümüyle, diğerlerinden örneklem.)
   2. Pin eşlemesi ve kutuplar: LM386 DIP-8 (1 GAIN, 2 −IN, 3 +IN, 4 GND, 5 OUT, 6 VS, 7 BYPASS, 8 GAIN),
      TDA2003 (1 +IN, 2 −IN, 3 GND, 4 OUT, 5 VS), BF245B (TO-92: şemadaki pin numarası ↔ G/S/D; ayak izi pin no ile tutarlı mı),
      elektrolitik + uçları, 1N5822 katot yönü, LED anot/katot.
   3. Teller: her F.Cu izi iki ucunda aynı ağda mı, yalnız yatay/dikey mi, gövde/ped üstünden geçiyor mu, kesişiyor mu, uzunluk ≤ 25.
   4. Sabit genişlik: `ag_iz_genislikleri.tsv` ile her ağın en ince = en kalın mı (güç 2,5, sinyal 2,0, istisnalar yukarıda)?
      Oval pedlere iz uzun uçtan mı giriyor? Pedler izden kalın mı? Besleme, hoparlör yolu, GND dönüşü kalın mı?
      GND bakır kaplama ile bütün GND pedleri bağlı mı (drc.json `unconnected_items`)?
   5. DRC/ERC: ihlal var mı, istisnalar gerekçeli mi?
   6. Üretilebilirlik: ince boğaz, çok yakın geçiş, kopma riski, delik/halka, kenar; lazer/asit için risk.
   7. Gürültü/yerleşim (bu sürümde ÖNEMLİ düzeyinde değerlendir): yukarıdaki ses/parazit maddeleri; giriş (J1→R5→Q1) yolunun güç/çıkış yollarına yakınlığı.
C. **Önceki bulgular hâlâ geçerli mi** (varsa).

## Kurallar
- Her bulgu için **kanıt** ver: dosya adı + satır/ref/koordinat. Doğrulayamadığını ayrı yaz; kök neden uydurma.
- "Doğru bulunanlar" listesine yalnız gerçekten kontrol ettiğini yaz (değer/pin uydurma).

## Çıktı biçimi
0. **ASIL SORU cevabı: DEVAM / KOŞULLU DEVAM / BIRAK** + gerekçe (5–8 satır), açık bağlantı başına tahmin tablosu
1. Özet (3–5 satır) ve genel karar: **GEÇTİ / DÜZELTME GEREK / KRİTİK**
2. Düzeltme kontrolü tablosu (varsa)
3. Bulgular tablosu: # | Önem (KRİTİK / ÖNEMLİ / KÜÇÜK / NOT) | Bulgu | Kanıt | Öneri
4. Doğru bulunanlar (kısa liste)
5. Doğrulanamayanlar
