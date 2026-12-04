# İnceleme brifi — 12 V gitar amfisi, tek yüzlü ev yapımı kart (v6 serisi)

Türkçe yaz. Sen bu kartı tasarlayan oturumdan BAĞIMSIZSIN; tasarımcının iddialarına güvenme, dosyalardan doğrula.
Yalnız bu klasördeki dosyaları oku. Hiçbir dosyayı değiştirme.

## Kart ne yapar
BF245B JFET giriş katı → LM386 (U1) → ISF ton yığını → Volume → TDA2003 (U2) güç katı → 4 Ω hoparlör / PJ-324M kulaklık.
12 V / 2 A adaptör → TB1 → F1 sigorta → güç anahtarı (P4/P5 kablo pedleri) → D1 1N5822 → V12.
Şema (`amfi_yeni.kicad_sch`, `sema.pdf`, `netlist.net`) DEĞİŞTİRİLMEMİŞ olmalı; kart şemaya uymalı.

## Üretim yöntemi ve kurallar (kullanıcının kuralları — öncelikli)
- Tek yüz: bakır yalnız alt yüzde (B.Cu). Delikler kaplamasız.
- Üst yüzdeki (F.Cu) izler bakır DEĞİL, **atlama telidir** (zil teli). İki ucu geçiş deliğidir (via). Teller az ve kısa olmalı,
  **parça gövdesinin üstünden geçmemeli**, birbirini kesmemeli, başka bir pedin/deliğin üstünden geçmemeli.
- Alt yüz iz genişliği ≥ 1,5 mm (tercihen ≥ 2 mm). Bakır–bakır boşluk ≥ 0,8 mm (tercihen ≥ 1 mm). Kenar boşluğu ≥ 1 mm
  (istisna: ön paneldeki J1/J2 jak pedleri fiziksel olarak kenarda).
- Pedler ve halka olabildiğince büyük; halka ≥ 0,35 mm.
- Bilinen bilinçli istisna: J2 (PJ-324M) R ve RN pedleri arası < 0,8 mm; RN boşta pin, köprü zararsız.
- Lazerle boya yakma + asit ile üretilecek: `ev-baskisi/01-...LAZER-negatif-aynali` dosyası kullanılacak.
- Ayak izi ADLARI şemayla eşleşsin diye korunmuş, bazılarının geometrisi değişmiş (açıklamalarda "v6:" notu):
  küçük elektrolitikler 3,5 mm bacak aralığı, TO-92 (Q1) orta bacak 2,54 mm geriye bükülü üçgen dizilim.
- Ön panel sırası değişmemeli: J1, RV4, RV1, SW1(kablo), RV2, RV3, J2, D2(LED), güç anahtarı(kablo).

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
   3. Teller: her F.Cu izi iki ucunda aynı ağda mı, gövde üstünden/ped üstünden geçiyor mu, kesişiyor mu, uzunluk.
   4. Akım ve genişlik: besleme (V12, TB1→F1→P4/P5→D1), hoparlör yolu (U2.4→C25→J2/TB2), GND dönüşü — kalın mı?
      GND bakır kaplama ile bütün GND pedleri bağlı mı (drc.json `unconnected_items`)?
   5. DRC/ERC: ihlal var mı, istisnalar gerekçeli mi?
   6. Üretilebilirlik: ince boğaz, çok yakın geçiş, kopma riski, delik/halka, kenar; lazer/asit için risk.
   7. Gürültü/yerleşim (NOT düzeyi): giriş (J1→R5→Q1) yolunun güç/çıkış yollarına yakınlığı.
C. **Önceki bulgular hâlâ geçerli mi** (varsa).

## Kurallar
- Her bulgu için **kanıt** ver: dosya adı + satır/ref/koordinat. Doğrulayamadığını ayrı yaz; kök neden uydurma.
- "Doğru bulunanlar" listesine yalnız gerçekten kontrol ettiğini yaz (değer/pin uydurma).

## Çıktı biçimi
1. Özet (3–5 satır) ve genel karar: **GEÇTİ / DÜZELTME GEREK / KRİTİK**
2. Düzeltme kontrolü tablosu (varsa)
3. Bulgular tablosu: # | Önem (KRİTİK / ÖNEMLİ / KÜÇÜK / NOT) | Bulgu | Kanıt | Öneri
4. Doğru bulunanlar (kısa liste)
5. Doğrulanamayanlar
