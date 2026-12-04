# E11 (v2.5.5) kart testi ve E13 düzeltmesi — 4 Aralık 2026

Araç: KiCad 10.0.8 (`kicad-cli pcb drc`, pcbnew Python). Test E11'in kopyasında yapıldı; E11 değişmedi. Devre tarafı: [`DEVRE_TESTI_ngspice.md`](DEVRE_TESTI_ngspice.md).

## 1. DRC
- **Kartın kendi kurallarıyla** (şematik eşliği, bütün önem dereceleri): 0 ihlal, 0 bağlantısız, 0 eşlik sorunu.
- **İstisnasız sıkı kurallarla** (0,8 mm boşluk, 1,0 mm kenar; `.kicad_dru` istisnaları kaldırıldı, susturulan denetimler açıldı):
  - **Kenara 0,2 mm bakır:** RV2 çıkışı (`Net-(RV2-Pad2)`, x 129–158) ve C10 ağı (x 37–91) pot sırasının altından kenara 0,2 mm geçiyor; J2.S izi 0,2/0,7 mm. YAPILACAKLAR'daki madde E11'de yapılmamış. Pot pedlerinin alt ucu ile kenar arası 3,0 mm; 2,0 mm iz + 0,8 boşluk + 1,0 kenar için 3,8 mm gerekiyor.
  - **GND kaplama kenara 0,2 mm (gizli kural hatası):** "On panel jak cevresi kenar" istisnası `A.intersectsCourtyard('J1')` koşuluyla yazılmış. Kaplama J1'e değdiği için istisna **bütün GND kaplamasına** uygulanıyor; kaplama her kenarda (ör. sol kenar boyunca) 0,2 mm'ye kadar doluyor. Kendi kurallarla DRC bunu göstermez.
  - Kaçınılmaz / etkisiz olanlar: U2 bacak arası 0,76 mm (TO-220-5 aralığı); J2.RN (boşta bacak) ↔ `Net-(C25-Pad2)` 0,29 mm; easter egg harf adaları ↔ GND 0,6 mm.
  - Parça (courtyard) çakışması yok. Via yok. Üst yüz teli yok (atlamalar R32, R33).

## 2. Kurallara göre ölçüm (YAPILACAKLAR "Değişmeyen kurallar")
- Bütün alt bakır izleri 2,0 mm. Güç izleri (V12, V2, V3, GND, hoparlör) için kural 2,5 mm: karşılanmıyor. Ortalama akım ≤0,6 A, 2,0 mm elektriksel olarak yeterli.
- Boğumlar: V2 ve `Net-(P2-Pin_1)` 1,85 mm, `Net-(U1-BYPASS)` 1,6 mm.
- 2,54 mm aralıklı parçalarda (U1, TR1, D2) oval ped kısa kenarı 1,6 mm, halka 0,4 mm (bilinen istisna). 0,8 mm matkap kayarsa halka kopabilir.
- Delik çapları bacaklara uygun (1N5822 1,6; TO-220 1,1; jaklar 1,6–2,3; potlar 1,3; klemensler 1,3).

## 3. Güç bölümü
- Merkezden U2'ye: C24 8,2 mm, R27 15,8, C6 20,8, C23 23,8, C1 31,8, C7 45,3 mm. Öneri: U2.5–U2.3 arasına alttan 100 nF seramik.
- U2 gövdesi üst kenara ~5 mm; R33 0,7 mm, C24 2,8 mm, MH3 6,8 mm yanında. Soğutucunun sığması gerçek parçayla prova edilmeli (gereken ≤ ~28 °C/W, devre testi Ö4).

## 4. E13 = v2.5.6 (`guncel/0_v2.5.6_E13_E11-kenar-duzeltmesi/`)
1. Alt kenar (ön panel) +1 mm: pot sırası altındaki izler kenara 1,2 mm, 2,0 mm genişlik korunarak.
2. Jak istisnası kaplamaya uygulanmıyor (`&& A.Type != 'Zone'`); GND kaplama her yerde ≥1 mm.
3. Sağ kenar +1 mm: kaplama geri çekilince LED D2'nin GND adası koptu (ada hoparlör iziyle çevrili; ana kaplamaya tek yolu P5'in yanından sağ kenar boyunca geçen şeritti). Sağ kenar uzayınca şerit 1,5 mm'ye çıktı. Alternatif: P5'i 1 mm sola kaymak.
- Parça, iz, şema aynı. Kart 178 × 98 → 179 × 99 mm. DRC kendi kurallarıyla 0/0; sıkı kurallarla yalnız madde 1'deki kaçınılmaz üçlü kalıyor.
- **Açık soru:** 10 × 20 cm plakette 99 mm yükseklik ~1 mm kesim payı bırakıyor. Sığmıyorsa seçenekler: (a) E11 boyunda kalıp pot altı izleri 1,2 mm'ye inceltmek, (b) E11'i olduğu gibi basıp dış hattı çizginin dışından kesip eğelemek.
- Potlar, jaklar ve LED artık kenardan 1 mm içeride: ön panele oturuşu prova edilmeli.
