# Sohbet kaydı: dumble amfi ilk çalıştırma testleri (11.12.2026)

Bu dosya 11 Aralık 2026 sohbetinin eksiksiz kaydıdır: kullanıcının soruları aynen, asistanın cevapları aynen.
Kullanıcı sorduğunda özetlenmeden, olduğu gibi aktarılır.
İlgili dosya: `kart-tasarimlari/TEST_LISTESI_2026-12-11.md` (yazdırılabilir test listesi, 2. cevapta oluşturuldu).

---

## 1. Kullanıcının sorusu

> dumble amfi projesini az önce tamamladım. henüz adaptöre takmadım ve son kontrollerini yapmak istiyorum. ohmmetre ile kontrol edebileceğim değerler neler? çalıştırmadan önce neler yapmalıyım? çalıştırdıktan sonra ayarları nasıl yapmalıyım? hoparlörle mi yoksa kulaklıkla mı çalıştırmalıyım?

## 1. Asistanın cevabı

Senin kartına (basılan E11, F1↔D1 yer değişimi yapılmış, 12 V / 2 A adaptör) göre hazırladım. Değerleri netlistten ve Micro-Cap'in DC sonuçlarından aldım.

### 1. Ohmmetreyle kontroller (adaptör takılı değilken)

Kart hiç enerji almadığı için kondansatörlerde yük yok, hemen ölçebilirsin. Elkolar ölçü aletinin akımıyla dolarken değer yavaş yavaş artar. Bu normaldir. Önemli olan değerin 0'da kalmamasıdır.

#### A. Kısa devre testleri (en önemlisi)
Siyah probu GND'ye koy (TB1 eksi ya da U2 pin 3).

| Nokta | Beklenen | Tehlike işareti |
|---|---|---|
| V12 (U2 pin 5 ya da C1 +) | Düşük başlar, yükselerek kΩ'lara çıkar | 0–10 Ω'da sabit kalıyorsa |
| V2 (U1 pin 6) | Aynı şekilde yükselir | Aynı |
| V3 (C5 +) | Aynı şekilde yükselir | Aynı |
| U2 pin 4 (TDA çıkışı) | 0 değil | 0 Ω |
| U2'nin komşu bacakları (1-2, 2-3, 3-4, 4-5) | Hiçbiri 0 değil | Bacaklar arası 0,76 mm, köprü riski en yüksek yer burası |
| LM386'nın komşu bacakları | Hiçbiri 0 değil (pin 2-4 ikisi de GND, onlar 0) | |
| Soğutucu ile V12 ve U2 pin 4 arası | 0 değil | TDA'nın tırnağı GND'dedir. Soğutucu R33'e ya da C24'e değmemeli |

#### B. Bilinen direnç değerleri
1 Ω ve 2,2 Ω'luk ölçümlerden önce probları birbirine değdir ve çıkan prob direncini sonuçtan çıkar.

| Nereden → nereye | Beklenen | Ne doğrulanıyor |
|---|---|---|
| U2 pin 5 (V12) → U1 pin 6 (V2) | ≈ 100 Ω | R1 |
| U1 pin 6 → C5 + | ≈ 1 kΩ | R2 |
| V12 → LED anodu | ≈ 2,2 kΩ | R3 |
| U2 pin 4 → U2 pin 2 | ≈ 220 Ω | R25 |
| U2 pin 2 → C23 + | ≈ 2,2 Ω | R26 |
| U2 pin 4 → C24 + | ≈ 1 Ω | R27 |
| J2 uç → J2 gövde | ≈ 10 Ω | R28 |
| J2 gövde → GND | ≈ 330 Ω | R29 |
| **TB2 + → TB2 −** (fiş takılı değilken) | Yükselip **≈ 340 Ω**'a oturur | Hoparlör yolu ve J2'nin kesici kontağı. OL çıkarsa J2'nin TN bacağı yanlış ya da kapanmıyor |
| Q1 gate → GND | ≈ 1 MΩ | R6 |
| J1 uç → Q1 gate | ≈ 33 kΩ | R5 |
| **Giriş toprağı (J1 gövde, TR1) → U2 pin 3** | **≈ 0 Ω** | **R32 köprüsü. Bu olmazsa giriş katının toprağı kopuk kalır** |
| R33 telinin iki ucu | ≈ 0 Ω | Hoparlör yolundaki köprü |
| Sigorta | ≈ 0 Ω | |
| Güç anahtarı (P4–P5) | Açıkken ≈ 0, kapalıyken OL | |

#### C. Diyot kademesiyle
- **D1 (artık F1 deliklerinde):** kırmızı prob TB1 + tarafında, siyah anahtar tarafındayken ≈ 0,2–0,4 V. Ters yönde OL. Ters takılıysa amfi hiç çalışmaz, zarar da görmez.
- **LED:** bir yönde hafif yanar ya da ≈ 1,8 V gösterir.
- **Q1:** gate bacağı `Q1-G` pedinde mi? (R5/R6 tarafı). G→S ve G→D ≈ 0,6–0,7 V olmalı.
- **J1 (panel jakı, kabloyla bağlı):** fiş yokken J1 uç → GND = 0 Ω. Fiş takılıyken ≈ 1 MΩ.
- **J2:** RN bacağının S ve TN ile bağlantısı olmamalı.

#### D. TR1 başlangıç ayarı
TR1'i Q1 source pedi ile GND arasında **≈ 3,5 kΩ**'a getir (simülasyondaki değer 3,45 k). Q1 takılıysa ölçüm biraz düşük çıkabilir, sorun değil. Asıl ayarı çalışırken gerilime bakarak yapacaksın.

### 2. Çalıştırmadan önce
1. **Gözle kontrol:** elkoların yönü (C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23, C25), LM386'nın çentiği, TDA'nın yönü. Lehim köprülerine lupla bak. Flux artıklarını izopropil alkolle temizle (gate girişi 1 MΩ, kirliliğe hassas).
2. **Sigorta T (gecikmeli) 1 A olsun.** Hızlı sigorta açılışta atabilir.
3. **U2 pin 5 ile pin 3 arasına alttan 100 nF** taktıysan tamam.
4. **TDA soğutucusu takılı olsun,** termal macunla.
5. **Adaptörü önce tek başına ölç:** uç artı mı, voltaj kaç? Yüksüz 12–13 V normal. 16 V üstündeyse kullanma.
6. **Düğmeleri sıfırla:** VOL en sol, GAIN düşük, DRIVE en sol, ISF ortada, SW1 ortada.
7. **İlk açılışta akımı sınırla.** Şu üç yoldan birini seç:
   - Multimetreyi **10 A girişinde** besleme hattına seri bağla. Boşta beklenen akım **≈ 45–55 mA** (TDA ≈ 36 mA + LM386 ≈ 5 mA + LED ≈ 4,5 mA). **200 mA'yı geçerse hemen fişi çek.**
   - Ya da hatta seri küçük bir 12 V oto ampulü kullan (5–10 W). Ampul parlak yanarsa bir yerde kısa devre var.
   - Ayarlı güç kaynağın varsa akım sınırını 300 mA yap.
8. **İlk 10 saniye:** koku, duman ya da ısınan parça var mı bak. TDA, R1, D1 ve R28'e parmağını değdir.

### 3. Çalıştırdıktan sonra: gerilimler ve ayarlar
Siyah prob GND'de, DC volt kademesi:

| Nokta | Beklenen |
|---|---|
| V12 | ≈ 11,3–11,8 V (sigorta ve diyot düşümüyle) |
| V2 (U1 pin 6) | ≈ 11,2 V |
| V3 (C5 +) | ≈ 10,7 V |
| LM386 çıkışı (pin 5) | ≈ V2 / 2 ≈ 5,6 V |
| TDA çıkışı (pin 4) | ≈ V12 / 2 ≈ 5,6 V |
| TDA girişi (pin 1) | ≈ 1,3 V. **Negatif çıkarsa C22'yi ters çevir** |
| TB2'deki hoparlör DC'si | ≈ 0 V (birkaç mV) |
| Q1 gate | ≈ 0 V |

**Ayar sırası:**
1. **TR1:** VOL sıfırdayken Q1 drain'ine bak (C10'un Q1 tarafındaki bacağı). Trimeri çevirerek **≈ 7 V**'a getir. Çok turlu bir trimer olduğu için yavaş değişir.
   - Drain V3'te (≈ 10,7 V) kalıyor ve hiç inmiyorsa Q1 iletmiyor. Büyük ihtimalle D ile G yer değiştirmiş, transistörü 180° çevir.
   - Drain 7 V'a çıkmıyorsa source direnci çok küçük demektir. TR1'i büyüt.
2. **Ses testi:** gitarı tak, VOL'ü yavaş aç. Sonra GAIN'i ve DRIVE'ı gez. DRIVE'ın ilk %70'i temiz ya da sıcak, son %30'u crunch–overdrive olmalı.
3. **Dinle:** yüksek GAIN'de ıslık ya da cızırtı (salınım) var mı? Uğultu var mı? Giriş kablosunu kısa ve mümkünse ekranlı tut.
4. **Isı testi:** 10–15 dakika orta-yüksek seste çal. Soğutucu sıcak ama elle tutulabilir olmalı. Tutulamıyorsa daha büyük soğutucu tak.
5. Tam seste akım **≤ ~0,6 A** olmalı.

### 4. Hoparlör mü, kulaklık mı?
**İlk açılışta hoparlörle çalıştır,** 4 Ω ya da 8 Ω. Değerli bir kabin değil, ucuz bir hoparlör olsun. 4 Ω'un altına inme. Sebepleri:
- İlk açılışta "pat" sesi, salınım ya da yanlış bir bağlantı olabilir. Kulaklıkta bunlar doğrudan kulağına gider.
- J2'nin bacakları gerçek parçada hiç ölçülmedi. R29 kopuksa ya da bacaklar yanlışsa kulaklığa zayıflatılmamış tam çıkış gelir.
- TDA2003 zaten 4 Ω yük için tasarlandı.

**Kulaklığı sonra dene:** hoparlörde her şey düzgün çalışınca VOL'ü sıfırla, kulaklığı tak. Hoparlörün kesildiğini doğrula. Kulaklığı önce kulağından uzakta tutup sesi yavaş aç.

⚠️ 8 Aralık'taki R28 kararın hâlâ geçerli: **J2'ye yalnız kulaklık tak.** Ses kartı, şarjdaki laptop ya da mikser takarsan R28 yanabilir.

Basılan kartın E11 olduğunu varsaydım. E13'ü bastıysan değerler aynı, söylemen yeterli. İstersen bu listeyi kartın üstünde nokta nokta işaretli bir "ölçüm haritası" sayfası olarak da hazırlayabilirim (lehim haritası gibi).

---

## 2. Kullanıcının sorusu

> amfi hoparlörü takılıyken mi yapayım testleri? bir de gitarımı korumaya yönelik testler de var mı? son durumda test listesini yeniden hazırla

## 2. Asistanın cevabı

### Hoparlör takılı mı olsun?

**Soğuk ölçümlerde ve ilk açılışta hoparlör sökülü olsun.** Sebepleri:
- 4 Ω'luk hoparlör ohmmetre ölçümlerini maskeler. Örneğin TB2'deki 340 Ω'luk kontrolü yapamazsın, çıkıştaki bir kısa devreyi de göremezsin.
- İlk açılışta çıkışta DC olup olmadığına bakmak gerekir. C25 kaçırıyorsa hoparlörün bobini yanabilir. TDA2003 yüksüz çalışırken zarar görmez, bu yüzden önce yüksüz ölçüp sonra hoparlörü bağlamak güvenli.
- Hoparlörü yalnız adaptör çekiliyken tak ya da sök.

### Gitarı korumak için testler var mı?

Var, ve bu kartta özellikle önemli. Girişte kuplaj kondansatörü yok: J1'in ucu R5 (33 k) üzerinden doğrudan Q1'in gate'ine gidiyor. Q1 doğru takıldıysa orada 0 V vardır ve sorun yoktur.

BF245B ters takıldıysa (D ile G yer değiştirmişse), giriş jakına birkaç volt DC gelebilir. Bu DC gitarın manyetiklerinden ve potlarından akar. Bu yüzden gitarı takmadan önce:
1. **Q1 gate pedi ≈ 0 V** olmalı.
2. **J1'e boş bir kablo tak** ve diğer ucunda uç ile gövde arasını ölç: **0,1 V'tan az** olmalı. **0,5 V'un üstündeyse gitarı takma.** Fiş takmadan ölçme: fiş yokken jakın kesici kontağı ucu GND'ye kısa devre ettiği için hep 0 gösterir.
3. Gitarı takıp çıkarırken amfinin VOL'ü sıfırda, gitarın volümü kısık olsun.
4. Tellere dokununca uğultu azalmalı. Artıyorsa ya da elektrik çarpması hissediyorsan dur: adaptör ya da topraklama sorunu var.

---

### Güncel test listesi

Listeyi yazdırıp tezgâhta işaretleyebilmen için dosyaya da kaydettim: `/home/gokturk/Projects/dumble-clone/kart-tasarimlari/TEST_LISTESI_2026-12-11.md`

| Aşama | Adaptör | Hoparlör | Gitar |
|---|---|---|---|
| 1–4 Soğuk kontroller | yok | **sökülü** | yok |
| 5 İlk enerji + ayar | var (akım sınırlı) | **sökülü** | yok (boş kablo) |
| 6 İlk ses | var | bağlı | yok |
| 7 Gitarla deneme | var | bağlı | bağlı |
| 8 Kulaklık | var | (kesilir) | bağlı |

**1. Gözle kontrol**
- Elko yönleri: C1, C3, C5, C7, C8, C9, C11, C12, C14, C22, C23, C25
- U1'in çentiği, U2'nin yönü, LED'in yönü
- Lehim köprüleri lupla: özellikle U2 bacakları, U1, J2 R–RN
- Flux temizliği
- Sigorta T 1 A
- U2 pin 5 ile pin 3 arasında 100 nF
- Soğutucu termal macunla takılı ve başka parçaya değmiyor

**2. Ohmmetre** (siyah prob GND'de)
- Kısa devre olmamalı: V12, V2, V3 → GND değeri yükselerek kΩ'a çıkmalı. U2 pin 4 → GND ve U2'nin komşu bacakları arası 0 olmamalı. Soğutucu → V12 ve soğutucu → çıkış 0 olmamalı.
- Değerler:

| Nereden → nereye | Beklenen |
|---|---|
| U2 pin 5 → U1 pin 6 | ≈ 100 Ω |
| U1 pin 6 → C5 + | ≈ 1 k |
| V12 → LED anodu | ≈ 2,2 k |
| U2 pin 4 → pin 2 | ≈ 220 Ω |
| U2 pin 2 → C23 + | ≈ 2,2 Ω |
| U2 pin 4 → C24 + | ≈ 1 Ω |
| J2 uç → gövde | ≈ 10 Ω |
| J2 gövde → GND | ≈ 330 Ω |
| TB2 + → TB2 − | ≈ 340 Ω'a oturur |
| R33 teli | 0 Ω |
| Sigorta | 0 Ω |
| Anahtar | açıkken 0, kapalıyken OL |

- Giriş tarafı:

| Ölçüm | Beklenen |
|---|---|
| J1 gövde → U2 pin 3 | ≈ 0 Ω (R32 köprüsü) |
| J1 uç → GND, fiş yokken | 0 Ω |
| J1 uç → GND, fiş takılıyken | ≈ 1 MΩ |
| Q1 gate → GND | ≈ 1 MΩ |

**3. Diyot kademesi**
- D1 (F1 deliklerinde): TB1 + yönünde 0,2–0,4 V, ters yönde OL
- LED: bir yönde iletir
- Q1'in gate bacağı R5/R6 pedinde olmalı: G→S ve G→D yönünde 0,6–0,7 V
- J2'nin RN bacağı S ve TN ile bağlantılı olmamalı

**4. Ön ayar**
- TR1'i source → GND arasında ≈ 3,5 kΩ'a getir
- VOL en sol, GAIN düşük, DRIVE en sol, ISF orta, SW1 orta
- Adaptörü tek başına ölç: uç +, 12–13 V

**5. İlk enerji** (hoparlör sökülü, akım sınırlı)
- Boşta akım ≈ 45–55 mA olmalı. **200 mA'yı geçerse fişi hemen çek.** İlk 10 saniye koku ve ısınmaya dikkat et.
- Gerilimler:

| Nokta | Beklenen |
|---|---|
| V12 | 11,3–11,8 V |
| V2 | 11,2 V |
| V3 | 10,7 V |
| U1 pin 5 | 5,6 V |
| U2 pin 4 | 5,6 V |
| U2 pin 1 | 1,3 V (negatifse C22'yi ters çevir) |

- **TR1 ayarı:** Q1 drain'ini ≈ 7 V'a getir. Drain 10,7 V'ta kalıp inmiyorsa Q1 ters takılmış.
- **TB2'deki DC 50 mV'tan az olmalı.** Fazlaysa hoparlörü bağlama.
- **Gitar koruması:** Q1 gate ≈ 0 V olmalı. J1'e takılı boş kablonun ucunda DC 0,1 V'tan az, AC ≈ 0 olmalı.

**6. İlk ses**
- Adaptörü çek, hoparlörü bağla (4–8 Ω, ucuz bir hoparlör), adaptörü tak.
- Açılışta küçük bir "pıt" sesi normal. Sürekli uğultu ya da ıslık olmamalı.

**7. Gitarla deneme**
- Takıp çıkarırken VOL sıfırda olsun. Sesi yavaş aç, sonra GAIN ve DRIVE'ı gez.
- Tellere dokununca uğultu azalmalı.
- 10–15 dakika orta-yüksek seste çal: soğutucu elle tutulabilmeli.
- Tam seste akım ≤ 0,6 A olmalı.

**8. Kulaklık** (en son)
- VOL sıfırken kulaklığı tak, hoparlörün kesildiğini kontrol et.
- Kulaklığı kulağından uzakta tutarak sesi yavaş aç.
- **J2'ye yalnız kulaklık tak.** Ses kartı ya da laptop takarsan R28 yanar.

İstersen bu listeyi kartın fotoğrafı üzerinde ölçüm noktaları işaretli bir sayfa olarak da hazırlayabilirim (lehim haritası gibi).

---

## 3. Kullanıcının isteği

> bu sohbeti baştan sona kaydet ve sorduğumda eksiksiz aktaracak şekilde tut

## 3. Asistanın cevabı

Sohbet bu dosyaya kaydedildi ve hafızaya işaretçi eklendi. Sorulduğunda bu dosya özetlenmeden aynen aktarılacak.
