# Dumble amfi (basılan E11): ilk çalıştırma test listesi (11.12.2026)

Kart: E11, F1↔D1 yer değiştirmiş, J1 panel tipi jak + kablo, U2 altında 100 nF.
Kaynak: netlist + Micro-Cap DC sonuçları (`simulasyonlar-microcap/01_DC_calisma_noktasi.md`).

## Kural: hangi aşamada ne bağlı?

| Aşama | Adaptör | Hoparlör | Gitar |
|---|---|---|---|
| 1–4 Soğuk kontroller | YOK | **SÖKÜLÜ** | YOK |
| 5 İlk enerji + ayar | VAR (akım sınırlı) | **SÖKÜLÜ** | YOK (boş kablo) |
| 6 Hoparlörle ilk ses | VAR | Bağlı | YOK |
| 7 Gitarla deneme | VAR | Bağlı | Bağlı |
| 8 Kulaklık | VAR | (kesilir) | Bağlı |

Hoparlörü yalnız adaptör çekiliyken tak ya da sök.

---

## 1. Gözle kontrol
- [ ] Elko yönleri: C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23, C25
- [ ] U1 (LM386) çentiği, U2 (TDA2003) yönü, LED yönü
- [ ] Lehim köprüsü (lupla): özellikle U2 bacakları (aralık 0,76 mm), U1, J2 R–RN
- [ ] Flux temizliği (izopropil)
- [ ] Sigorta **T (gecikmeli) 1 A**
- [ ] U2 pin 5 – pin 3 arasında 100 nF
- [ ] Soğutucu + termal macun; soğutucu başka parçaya (R33, C24) değmiyor

## 2. Ohmmetre (adaptör yok, hoparlör sökülü)
Siyah prob GND'de (TB1 −, U2 pin 3). Elkolar dolarken değer yükselir. Bu normaldir.

**Kısa devre yok mu?**
- [ ] V12 (U2 pin 5) → GND: yükselerek kΩ'a çıkıyor, 0'da kalmıyor
- [ ] V2 (U1 pin 6) → GND: aynı
- [ ] V3 (C5 +) → GND: aynı
- [ ] U2 pin 4 → GND: 0 değil
- [ ] U2 komşu bacakları (1-2, 2-3, 3-4, 4-5): hiçbiri 0 değil
- [ ] Soğutucu → V12 ve soğutucu → U2 pin 4: 0 değil

**Değerler** (1 Ω ve 2,2 Ω'luk ölçümlerde prob direncini çıkar):
- [ ] U2 pin 5 → U1 pin 6 ≈ 100 Ω (R1)
- [ ] U1 pin 6 → C5 + ≈ 1 kΩ (R2)
- [ ] V12 → LED anodu ≈ 2,2 kΩ (R3)
- [ ] U2 pin 4 → U2 pin 2 ≈ 220 Ω (R25)
- [ ] U2 pin 2 → C23 + ≈ 2,2 Ω (R26)
- [ ] U2 pin 4 → C24 + ≈ 1 Ω (R27)
- [ ] J2 uç → J2 gövde ≈ 10 Ω (R28); J2 gövde → GND ≈ 330 Ω (R29)
- [ ] TB2 + → TB2 − (fiş yok) yükselip ≈ 340 Ω'a oturuyor. OL çıkarsa J2'nin kesici kontağı çalışmıyor
- [ ] R33 telinin iki ucu ≈ 0 Ω
- [ ] Sigorta ≈ 0 Ω; güç anahtarı açık ≈ 0, kapalı OL

**Giriş / gitar tarafı:**
- [ ] J1 gövde → GND (U2 pin 3) ≈ 0 Ω (R32 köprüsü + jak kablosu)
- [ ] Fiş yokken J1 uç → GND ≈ 0 Ω (kesici kontak)
- [ ] Fiş takılıyken J1 uç → GND ≈ 1 MΩ (R5 33k + R6 1M)
- [ ] Q1 gate pedi → GND ≈ 1 MΩ; J1 uç → Q1 gate ≈ 33 kΩ

## 3. Diyot kademesi
- [ ] D1 (F1 deliklerinde): kırmızı prob TB1 +, siyah anahtar tarafı ≈ 0,2–0,4 V; ters yönde OL
- [ ] LED: tek yönde yanar ya da ≈ 1,8 V gösterir
- [ ] Q1: gate bacağı `Q1-G` pedinde (R5/R6 tarafı); G→S ve G→D ≈ 0,6–0,7 V
- [ ] J2 RN bacağının S ve TN ile bağlantısı yok

## 4. Ön ayarlar
- [ ] TR1: Q1 source → GND ≈ 3,5 kΩ
- [ ] VOL en sol, GAIN düşük, DRIVE en sol, ISF orta, SW1 orta
- [ ] Adaptör tek başına: uç +, yüksüz 12–13 V (16 V üstündeyse kullanma)

## 5. İlk enerji (hoparlör sökülü, gitar yok)
Akımı sınırla: multimetre 10 A girişinde seri bağlı, ya da seri 12 V 5–10 W ampul, ya da ayarlı kaynakta 300 mA sınır.
- [ ] Boşta akım ≈ 45–55 mA. **200 mA'yı geçerse fişi hemen çek**
- [ ] İlk 10 saniye: koku/duman yok; TDA, R1, D1, R28 ısınmıyor
- [ ] LED yanıyor

DC volt, siyah prob GND'de:
- [ ] V12 ≈ 11,3–11,8 V
- [ ] V2 ≈ 11,2 V
- [ ] V3 ≈ 10,7 V
- [ ] U1 pin 5 ≈ 5,6 V (V2/2)
- [ ] U2 pin 4 ≈ 5,6 V (V12/2)
- [ ] U2 pin 1 ≈ 1,3 V. Negatif çıkarsa C22'yi ters çevir
- [ ] **TR1 ayarı:** Q1 drain (C10'un Q1 tarafı) ≈ 7 V
  - drain ≈ 10,7 V'ta kalıyorsa Q1 iletmiyor (D/G ters olabilir, 180° çevir)
- [ ] **Hoparlör çıkışı DC:** TB2 + → TB2 − < 50 mV. Daha yüksekse C25 kaçırıyor: hoparlörü bağlama

**Gitar koruması:**
- [ ] Q1 gate pedi ≈ 0 V
- [ ] **J1 ucundaki DC:** J1'e boş bir kablo tak, kablonun diğer ucunda uç–gövde arası < 0,1 V olmalı. **0,5 V'un üstündeyse gitarı TAKMA:** Q1 ters takılmış olabilir ve manyetiklere DC akar
- [ ] Aynı kabloda AC volt ≈ 0 (birkaç mV)

## 6. Hoparlörle ilk ses
- [ ] Adaptörü çek → hoparlörü TB2'ye bağla (4–8 Ω, ucuz bir hoparlör; 4 Ω'un altına inme) → adaptörü tak
- [ ] VOL sıfırken: açılışta küçük bir "pıt" sesi normal. Sürekli uğultu ya da ıslık olmamalı
- [ ] VOL'ü biraz aç: hafif hışırtı normal. Islık/cızırtı varsa salınım var, kapat

## 7. Gitarla deneme
- [ ] Gitarı takıp çıkarırken amfinin VOL'ü sıfırda, gitarın volümü kısık
- [ ] VOL'ü yavaş aç; sonra GAIN ve DRIVE'ı gez (DRIVE'ın son %30'u crunch–overdrive)
- [ ] Teller ya da köprüye dokununca uğultu azalmalı. Artıyor ya da elektrik çarpması hissediyorsan dur: adaptör ve topraklama sorunu var
- [ ] 10–15 dakika orta-yüksek seste çal: soğutucu sıcak ama elle tutulabilir
- [ ] Tam seste akım ≤ ~0,6 A

## 8. Kulaklık (en son)
- [ ] VOL sıfır → kulaklığı tak → hoparlör sesi kesildi mi?
- [ ] Kulaklığı kulağından uzakta tutarak sesi yavaş aç; ses çok düşük olmalı (≈ −33 dB)
- [ ] **J2'ye yalnız kulaklık takılır.** Ses kartı, şarjdaki laptop ya da mikser takarsan R28 yanar (karar 08.12)
