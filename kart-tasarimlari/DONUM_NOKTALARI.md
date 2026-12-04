# Dönüm noktaları — sıkışırsak buradan devam

Dumble-clone kartı için "gerekirse buraya döneriz" diye bırakılan her şey, eskiden yeniye doğru.
Yeni bir yedek ya da "kenarda dursun" kararı geldiğinde bu listeye eklenir.
Son güncelleme: 2026-12-04 (E10/E11/E12: vida delikleri + easter egg, flaşa yazıldı).

Yollar `~/Projects/dumble-clone/` altındadır. Commit kısaltmaları `kart-v6-kalin-yol` dalındadır; aksi yazılıysa başka daldadır.

> **Hızlı cevap (04.12, öğleden sonra):** flaşta artık **E11 = v2.5.5** (E9 tabanlı, üretim adayı), **E12 = v2.6.1** (E8 tabanlı) ve **E10 = v2.5.4** (E7 tabanlı) var. Üçünde de senin elle taşıdığın vida delikleri (MH2 109,1/32,9, MH4 38,1/74,7) ve B.Cu easter egg (kırık sap Les Paul + "hope this outlives / ur guitar") var; başka fark yok, DRC 0/0. Easter egg'siz tabanlar (E7, E8, E9) `yedekler/` altında değişmeden duruyor. Kopyalar: `guncel/1–3`.
>
> **Hızlı cevap (03.12, akşam):** senin son el çizimin **E7 = v2.5.0** (`yedekler/v2.5.0_E7_KULLANICI-son-el-cizimi_FLAS_2026-12-02/`), flaştaki halle birebir aynı (sha256 `57acd4b4`, 03.12 20:36'da flaştan doğrulandı). En iyi model **E8 = v2.6.0** (`yedekler/v2.6.0_E8_ORTAK-MODEL_iki-incelemede-1_2026-12-03/`): iki bağımsız puanlamada da 1. Kopyalar ve güçlü adaylar: ana dizindeki `guncel/`. Otomatiklerin en temizi **C1 = v1.12.1 (v12-final)**, kör incelemede otomatiklerin en iyisi **v1.7.0 (v7)**.
> Sürüm numaraları: v0.x eski dönem, v1.x otomatik (v12 → v1.12.0), v2.x elle (E1 = v2.0.0 … E8 = v2.6.0). Tam liste `00_HANGISI_NE.md`.

---

## A. Yeniden tasarım öncesi: eski kart (`main` dalı)

| # | Nerede | Hal |
|---|---|---|
| A1 | `main` dalı, `kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/` (commit `cd2a0a0`, 20.11) | Kullanıcının elle başlattığı **eski "Kart v5"**: 185×96, 0,4 mm ince yollar, 2 bağlantı çizilmemiş. Devresi eski kart v4 ile aynı (Rev 5 + RV4 DRIVE). Bütün yeniden tasarım bu şematikten başladı. **Ana şematik ve alışveriş listesi burada, JP1 dahil.** |
| A2 | GitHub'daki eski dallar | Daha eski denemeler: `kart-v2`, `kart-v3` (8 köprülü taslak), `kalin-yollar`, `yeni-kart`, `kicad`, `rev5-12v-isf-amfi`. Yalnız tarih için. |

## B. Otomatik tasarımın ilk dönemi: v1–v7, 185×96 (27–28.11)

| # | Nerede | Hal |
|---|---|---|
| B1 | `eski/v1.4.0_oto-v4_bogulma-cozuldu_2026-11-28/`, `../eski/v1.5.0_oto-v5_2026-11-28/` (commit `4f5a794`) | **v4: boğumlanma ilk kez çözüldü.** Her ağ tek genişlikte, damla birleşimleri var, 2 mm'nin altındaki yol oranı %39,6'dan %9,7'ye indi. v3 yerleşimi kullanıldı, 19 tel. v5'te kaplama kenardan 1 mm içeride. İkisinin incelemesi de DÜZELTME GEREK. |
| B2 | `eski/v1.6.0_oto-v6_2026-11-28/`, `../eski/v1.7.0_oto-v7_185x96-son-tam_2026-11-28/` (commit `8abdc17`) | Güç katı yeniden yerleşti. V12 ve hoparlör hattı tamamen bakırda, ön panel sabit. 185×96'daki son tam bağlı kartlar bunlar, ama 1,5 mm ve 25 mm tel kuralları gelmeden önce yapıldılar. |
| B3 | `eski/v1.7.1_oto-k16-r4_185x96-yeni-kurallar_2026-11-28`, `k16_r7` (commit `4721307`, GitHub'da) | Yeni kurallarla **185×96'nın en iyi iki denemesi**, ikisi de tam bağlı değil. k16_r4: 1 açık (R19–R20 teli R20'nin üstünden geçmek zorunda), 15 tel. k16_r7: 2 açık, 13 tel. Kart 96 mm'ye küçültülmek istenirse buradan başlanır. |

## C. v12 dönemi: 185×116 (28–29.11)

| # | Nerede | Hal |
|---|---|---|
| C0 | `eski/v1.12.0_oto-v12_ilk-GECTI_2026-11-28/` (commit `104b6e7`, GitHub'da `4721307`) | **v12: ilk GEÇTİ alan kart.** 16 tel, DRC 0/0/0, baskı dosyaları hazır. Sabit iz kuralından önceki hal: izler 1,5–3,0 mm. |
| C0' | Commit `4721307` (28.11 23:56, GitHub'da) | **"Başla demeden önceki durum."** 29.11 02:00'de kullanıcı "şu anki denemeleri durdur ve sadece başla demeden önceki duruma geri dön" dedi ve buraya dönüldü. Gece akışı bu noktadan yeniden başlatıldı. |
| **C1 ★** | `eski/v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/` (commit `43e4b49`, 29.11) | **Baskıya en hazır kart.** 3. incelemeden GEÇTİ, 185×116,5, DRC 0/0/0, 17 yatay ya da dikey tel. Kurallara uyuyor: sabit 2,0/2,5 mm iz, oval ped, TDA2003 pedi 2,6×3,4. `ev-baskisi/` hazır. Kullanıcının sözü (29.11 19:54): **"v12 şimdilik kenarda dursun. nasılsa commit var daha sonra kaldığımız yerden devam ederiz."** Açık kalanlar: C1 GND'si tek tel, kaplamada 1,5 mm'den ince küçük sivri uçlar. Bu kartta baskı denenmedi. |

## D. 2. ve 3. adım: sinyal akışı düzeni (29–30.11)

| # | Nerede | Hal |
|---|---|---|
| D1 | `eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/` (commit `7b1bb15`) | Sinyal akışı adayı, 19 tel. İki inceleme DÜZELTME GEREK dedi: TDA2003 GND'sini V12 izi kesiyor, yıldız GND yok. |
| D2 | `eski/v1.14.0_oto-v14_son-oto-aday_2026-11-30/` (commit `c175ca1`) | **Son otomatik aday.** DRC 0/0/0, 13 tel. İnceleme yarıda kaldı, raporu yok. |
| D3 | `kart-tasarimlari/deney/` (yalnız yerelde, git dışı, 3,2 GB) | Kenarda kalan ara adaylar:<br>• `adim2/s2/son_r2b`: 2 açık, 12 tel.<br>• `adim3/t1/f63`, `g64`: 1 açık, 14 ve 19 tel.<br>• `adim3/t3/v71`: 1 açık, 20 tel.<br>• `adim4/n2/m81`: v14'ün kaynağı.<br>• `adim4/g1`, `g2` (`*_yer.json`): güç bölümü için elle verilen sabit konumlar. |
| D4 | `DURUM.md` "Güç bölümü analizi" ve `YAPILACAKLAR.md` "Kenarda kayıtlı fikirler" | Kullanıcının "kenarda kayıtlı kalsın unutulmasın" dediği fikirler (30.11 10:34):<br>• Parçayı atlama gibi kullanmak.<br>• Şematiği kopyala-yapıştır (denendi, en kötü sonuç).<br>• Güç bölümü önerisi: U2 altında GND omurgası, hoparlör gidiş-dönüşü yan yana, MH2 (209,16) ve MH5 (209,5;80,9). |

Git'teki son işli durum: `b371065` ("işlemler sonlandırıldı, sonraki adım elle tasarım"). `kart-v6-kalin-yol` dalında 31 commit henüz GitHub'a gönderilmedi; v12-final, v13 ve v14 yalnız yerelde.

## E. Elle çizilen kart (`kart-tasarimlari/v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/`, şu anki iş, 30.11)

Bu bölümün hepsinde JP1 kaldırılmış (J1.TN doğrudan GND), E1 ve onu üreten ara an hariç. Kullanıcının kararı: "diğerlerinde kaldırma sadece şu an açık olan dosyada kaldır".

| # | Ne zaman | Nerede | Hal |
|---|---|---|---|
| E1 | 30.11 14:22 | `yedekler/v2.0.0_E1_bos-kart-onpanel-ve-anahtar-pedleri_2026-11-30/` | Elle yerleşime başlamadan önce. Parçalar bloklara ayrılmış ve notlu, ön panel kilitli, anahtar yasak bölgeleri ve P1–P5 pedleri hazır. JP1 henüz duruyor. sha256 `ecd84f65…`. |
| **E2 ★** | 30.11 23:48 | `yedekler/v2.1.0_E2_KULLANICI-tum-parcalar-yerlesti_2026-11-30/` | **ANA DÖNÜM NOKTASI.** 79 devre parçasının hepsi elle yerleştirildi, MH1–MH5 yığında. Yol, GND dökümü ve kart çerçevesi yok. Notlar temizlendi. C25, C24 ve R27 x=216'yı aşıyor (genişlik 229 mm, sınır 190). Ayrıntı klasördeki `DURUM.txt`'de. sha256 `52d4b88d…`. |

| **E3 ★** | 01.12 ~00:30 | `yedekler/v2.2.0_E3_vida-delikleri_2026-12-01/` | **Kullanıcı: "beğenmezsem son durum burası olsun".** E2 + sağ taraf düzeltmeleri (sağ blok içeri/sola/aşağı, D1 P5 üstünde), etiket yazıları düzeltildi, kart altı notlar silindi, MH1–MH5 yerleşti (üst sıra y=31,5). Yerleşim x 31,5–215, y 28–126,3 (~186,5×100). Sonraki adım (dikey sıkıştırma, üst 39,2'ye, ~186,5×89) bunun üstüne yapıldı. sha256 `4b2b83ea…`. |

| **E4 ★** | 01.12 00:39 | `yedekler/v2.3.0_E4_KULLANICI-yollar-oncesi_2026-12-01/` | **Yollardan / Freerouting denemesinden önceki son hal.** E3 + dikey sıkıştırma, vida delikleri hizalı (üst y=42,7, alt y=75), çerçeve 186,5×88,5 mm (30–216,5 × 37,5–126), yakın parçalar tam hizada, D1 kullanıcı tarafından biraz sola alındı. sha256 `5469d554…`. Freerouting denemeleri `deney/v2.3.0-deney_freerouting_2026-12-01/` içinde, asıl dosyaya dokunmadan. |

| **E5** | 01.12 01:10 | `yedekler/v2.3.1_E5_CLAUDE-sag-blok-ve-kaplama_2026-12-01/` | **Claude'un son tasarımı.** E4 + Claude'un tavlamayla dizdiği sağ blok (U2 TB1–TB2 arasında, F1 ortada, D1 aşağıda) + anahtar bölgeleri alt yüzde serbest + GND kaplama. Yol yok. Otomatik yönlendirilmiş hali `../eski/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/`, inceleme: BIRAK. **Kullanıcının son tasarımı = E4.** |

| **E6 ★** | 02.12 ~01:45 | `yedekler/v2.4.0_E6_KULLANICI-elle-yollar_2026-12-02/` | **Kullanıcının elle yol çizimi (son hal, kenarda).** E2 üzerine kullanıcının sağ bloğu + MH1–MH5 + çerçeve 178×97,7 + GND kaplama; 172 elle çizilmiş iz, hepsi B.Cu ve 2,0 mm (kullanıcı kararı). DRC: 7 kısa devre, 35 boşluk, 4 açık sinyal, 7 GND adası, MH5–F1 çakışması. User.Comments silindi, silk kırpıldı (silk uyarısı 0), lib_footprint_mismatch ignore. Ayrıntı klasördeki `DURUM.txt`. pcb salt okunur, sha256 `ce9a4b15…`. |
| **E7 ★** | 02.12 23:26 | `yedekler/v2.5.0_E7_KULLANICI-son-el-cizimi_FLAS_2026-12-02/` | **Kullanıcının son el çizimi = flaştaki hal** (flaşta `dumble_kart_2026-12-02/`). E6 → 0212b (13:45, 2 açık) → kullanıcı 0 Ω atlamaları R32 (GND) ve R33 (C25-Pad1) koyup yolları düzenledi + Claude'un küçük düzeltmeleri (kalıntı izler, R33/V12 boşluğu, MH5, MH3 karta, TB1.2 tam bağlantı). DRC 0/0 ama jak kenar kuralı hatası yüzünden 1 mm kenar kontrolü fiilen kapalı. Kaynak `deney/v2.5.0_E7-KAYNAK_0212c_2026-12-02/`. pcb salt okunur, sha256 `57acd4b4…`. |

| **E8 ★** | 03.12 ~01:00 | `yedekler/v2.6.0_E8_ORTAK-MODEL_iki-incelemede-1_2026-12-03/` | **Ortak model (Claude + bağımsız inceleyici, ONAYLI).** E7 + rapor düzeltmeleri: kenar kuralı düzeltildi, pot izleri 0,2 istisna, kaplama kenarı 0,5; C6 U2 yanına; üç düz GND teli W1–W3 (G10–G15, ≤25 mm); R33 tel köprü; Q1 "düz yüz →". Toprak yolu U2.3→TB2 161→54 mm, →C1 185→47, →C24 102→20. DRC 0/0. Kaynak `deney/v2.6.0_E8-KAYNAK_ortak-0312e_2026-12-03/`, ayrıntı `DEGISIKLIKLER.md`. pcb salt okunur, sha256 `a7f2a846…`. |
E1–E8 tam proje kopyasıdır.

**v15 (01.12, `../eski/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/`):** E4 + sağ blok tavlamayla yeniden dizildi + eski otomatik akış (`deney/v1.15.0-deney_oto-akis-turu_2026-12-01/t1`, maliyet 40): 11 açık, 9 tel, 0 ihlal. Bağımsız inceleme (`../eski/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/inceleme/RAPOR.md`): **BIRAK, v12-final'e dön** (sağ üçte birde güç / hoparlör / VOL yolları yapısal olarak kesişiyor; tahmini +8–13 tel; sol üçte iki iyi). Ayrıca: TDA2003 yerel dekuplajı yok (C6/C7 U2'ye ~60 mm), BF245B bacak sırası datasheet ile doğrulanmalı. Aşağıdaki ara anlar ise tek dosyadır ve `yedekler/ara-anlar_v2.1-v2.3_2026-11-30/` klasöründedir:

- `1_2132_…kicad_pcb` ve `1_2127_…kicad_sch`: JP1 kaldırılmadan önceki kart ve şematik.
- `2_2205_…kicad_pcb`: GİRİŞ ve LM386 dizilmiş, TON dizilirken, 1. not temizliğinden önce.
- `3_2312_…kicad_pcb`: bütün parçalar dizilmiş, 2. not temizliğinden önce.
- `4_0002_sag-taraf-1-duzeltme.kicad_pcb` (01.12): E2 + Claude'un 1. sağ taraf düzeltmesi (C24, R27, C25 kartın içine; D1 3 mm aşağı). 2. düzeltmeden (sağ üst aşağı alındı) önceki hal.
- `5_sag-taraf-2-duzeltme.kicad_pcb` (01.12): sağ üst köşe y≈30 hizasına indirilmiş hal (R25, R26, C23, R27, C24 taşındı). Sağ blok 15 mm sola kaydırılmadan önce.
- `6_sag-blok-15mm-sola.kicad_pcb` (01.12): sağ blok 15 mm sola kaydırılmış hal. 10 mm aşağı kaydırılmadan önce (D1 ve C23 o adımda yer değiştirdi).
- `7_vida-delikleri-oncesi.kicad_pcb` (01.12): sağ blok 10 mm aşağıda, etiket yazıları düzeltilmiş. Kart altındaki notlar silinmeden ve MH1–MH5 yerleştirilmeden önce.
- `8_sikistirma-sonrasi_cerceve-oncesi.kicad_pcb` (01.12): dikey sıkıştırma yapılmış (üst 39,2). Vida delikleri hizalanıp kart çerçevesi (30–216,5 × 37,5–126; 186,5×88,5) çizilmeden önce.
- `9_hizalama-oncesi.kicad_pcb` (01.12): çerçeve çizilmiş, MH4/MH5 y=66. Neredeyse hizalı parçalar tam hizaya çekilmeden ve MH4/MH5 y=75'e indirilmeden önce.
- `10_sag-blok-yeniden-dizim_yer.json` (01.12 00:50): E4'ten sonra sağ blok kesişmeleri azaltmak için yeniden dizildi (tavlama, kesişme 13→4). Bu dosya yalnız yeni konumlar; öncesi = E4. Aynı hal `../eski/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/` klasörüne kopyalandı ve eski otomatik akış `deney/v1.15.0-deney_oto-akis-turu_2026-12-01/` içinde onun üstünde çalıştırıldı.
- `11_kaplama-oncesi.kicad_pcb` (01.12 01:11): yeni sağ blok yerleşmiş hal. Anahtar bölgeleri alt yüzde yollara açılmadan (yalnız F.Cu yasak) ve GND kaplaması eklenmeden önce.

KiCad'in kendi yerel geçmişi `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/.history/` klasöründedir. Her kayıt ve otomatik kayıt ayrı bir adımdır.

`v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/` ve `yedekler/` henüz git'e işlenmedi.

---

## F. 03.12: puanlamalar, yeniden adlandırma, kopyalar

| # | Nerede | Hal |
|---|---|---|
| F1 | `degerlendirme/PUANLAMA_2026-12-03.md` | 1. bağımsız puanlama (kriterler verilerek, 13 kart): E8 73,9 · v12-final 67,2 · E7 65,5 · v14 61,2 … v15 40,4. |
| F2 | `degerlendirme/KOR_PUANLAMA_2026-12-03.md` (+ `KOR_ANAHTAR_2026-12-03.txt`) | Kör puanlama (kart adları gizli, kriter verilmedi, üretim Creality Falcon 2 40 W): E8 82,4 · E7 79,8 · v7 69,1 · v6 68,5 … v12-final 61,8 (9.). Kopyalar `~/kor-inceleme-2026-12-03/`. |
| **F3 ★** | ana dizinde `guncel/` (eskiden `kart-tasarimlari/EN-GUNCEL-VE-ADAYLAR/`) | Kopyalar: 1 E8, 2 E7, 3 v12-final, 4 v7, 5 v14 (`OKU_BENI.txt`). Asıllar yerinde. |
| F4 | `YENIDEN_ADLANDIRMA_2026-12-03.md`, `geri_al_adlandirma_2026-12-03.sh` | 48 klasör sürüm numarasıyla yeniden adlandırıldı, her birine `SURUM_NOTU.txt`. Notların eski halleri `.adlandirma-yedegi_2026-12-03/`. Geri alma betiği klasörleri eski adlarına döndürür. |

Bulgular (iki puanlamada ortak): v1.4.0–v1.7.0'ın "DRC 0" sonucu sahte ("Termal kol" kuralı); E7'nin zayıfı C6'nın U2'den 62 mm uzak olması; E8 üretmeden önce pot altı izler (RV2 çıkışı, Gain girişi) kenardan en az 1 mm içeri alınmalı, W1–W3 telleri yalnız Eco1'de çizili (montaj çıktısı gerek), R33 yerine 0,8 mm tel.

| F5 | `DUZEN2_2026-12-03.md`, `geri_al_duzen2_2026-12-03.sh` | Düzen 2: eski `guncel/kicad` (ana şematik + kart v5) → `v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/`; `eski/` kartları → `kart-tasarimlari/v0.x_…`; kopyalar → ana dizinde yeni `guncel/`; sim → `simulasyonlar-microcap/`; parça görselleri → `parca-gorselleri/`; k16_r4/r7 → `v1.7.1_…`/`v1.7.2_…`; `deney-arsivi` → `../eski/v1-oto-deney-ozetleri`; deney/ içindeki 356 adsız otomatik deneme → `deney/v1-oto-akis-denemeleri_2026-11-27_12-01/`. Geri alma: önce bu betik, sonra F4'ünki. |

| **F6 ★** | GitHub `main` (03.12) | Düzen 3 + yayın: v0.1–v0.4 ve bütün v1.x kartlar ana dizinde `eski/` altına (sürüm adıyla), en güncel kartlar `guncel/`, ana sayfa README yenilendi. Eski dallar `eski/…` önekiyle sürüm adlı. Bu noktadan sonra geri dönüş git geçmişiyle yapılır. |

## Geri dönme

1. Önce kullanıcıya sorulur.
2. KiCad'de Ctrl+S yapılır ya da KiCad kapatılır.
3. Kaynağa göre:
   - **E yedekleri:** dosyalar `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/`'e kopyalanır, sonra KiCad'de File → Revert yapılır.
   - **v-klasörleri (B, C, D):** klasör kopyalanarak yeni bir çalışma klasörü açılır. Eski klasörün üstüne yazılmaz.
   - **Yalnız committe kalan hal:** `git worktree` ya da `git show <commit>:<yol>` ile alınır. Çalışan dal değiştirilmez.

**01.12 20:15:** Kullanıcının isteğiyle E2, `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/` çalışma klasörüne geri yüklendi (pcb + prl; pro/sch/dru zaten aynıydı). Çalışma dosyası artık E2 (sha256 `52d4b88d…`), yazılabilir. Önceki içerik E5 yedeğinde duruyor (birebir aynıydı). Kullanıcı sağ bloğu E2 üzerinden elle yeniden kuruyor.

**01.12 20:44:** Kullanıcı E2 üzerinde sağ bloğu elle yeniden dizdi ve kaydetti → `yedekler/ara-anlar_v2.3-v2.4_2026-12-01/01_E2-uzerine-sag-blok_2044.kicad_pcb`. Rat kesişmesi (GND hariç, MST): 15 (sol 5, sağ 10); karşılaştırma E2 13, E4 18, E5 9, v12-final 1. Ardından kartın altındaki 69 not/blok çerçevesi (User.Comments, y≥128) silindi; MH1–MH5 hâlâ aşağıda yığında.

**01.12 21:15, öneri (yalnız inceleme):** `deney/v2.3.2-deney_claude-oneri1_2026-12-01/oneri/` = kullanıcının 20:44 kaydı + Claude tavlaması (`tavla2.py`, kendi rat-kesişme ölçütü). Sağ blokta güç koridoru: TB1 (198,40) → F1 dikey (203,53) → P4, P5 → D1 dikey (212,71). U2 x=182,5 (yönü aynı). C7 sola değil U2 yanına, TB2 (151,87). Sol parçalar en çok ~8 mm kaydı (C1 17 mm). P1–P5 ve ön panel sabit. Kesişme 15 → 3 (sol 0). Kopyaya Edge.Cuts 30–216,5 × 28–128 eklendi; anahtar bölgeleri yalnız F.Cu. Asıl dosyaya dokunulmadı.

**01.12 ~21:40:** Kullanıcının isteğiyle senin el yerleşimin (20:46, notlar silinmiş) hizalandı + dikeyde ön panele doğru sıkıştırıldı (`deney/v2.3.3-deney_hizala-sikistir_2026-12-01/hizala.py`: göz kararı hizalar ±1 mm içinde tam hizaya, sıkıştırmada rat kesişmesi 15 artmadı, bağlantı çizgilerinin yabancı pede ped+2 mm yaklaşması artmadı, parçalar arası ≥2 mm). Çerçeve 33,2–211,2 × 35,7–126 (178×90,3), GND kaplama alt yüz (min 1,5, boşluk 0,8, termal 1,0/1,5), anahtar bölgeleri yalnız F.Cu. DRC 0 hata, 89 bağlanmamış (yol yok). Öncesi: `yedekler/ara-anlar_v2.3-v2.4_2026-12-01/02_notlar-silindi_hizalama-oncesi_2046.kicad_pcb`. MH1–MH5 hâlâ yığında.

**01.12 ~21:50:** Kullanıcı hizalama + sıkıştırmayı geri aldırdı ("kalanıyla ben ilgileneceğim"). elle-cizilen = 02 (20:46 el yerleşimi, notlar silinmiş) + yalnız GND kaplama (alt yüz, parça kapsamı +1,5 mm, 33,2–211,2 × 28,3–126). Çerçeve yok, anahtar bölgeleri olduğu gibi (iki yüz). Hizalı/sıkışık hal: `yedekler/ara-anlar_v2.3-v2.4_2026-12-01/03_hizali-sikisik-kaplamali_2140.kicad_pcb`.

**01.12 ~21:55:** elle-cizilen'e çerçeve (Edge.Cuts) çizildi: 33,2–211,2 × 28,3–126 = 178 × 97,7 mm; GND kaplama sınırı aynı. Öncesi `04_cerceve-oncesi.kicad_pcb`.

**01.12 ~22:05:** MH1–MH5 yerleştirildi (elle-cizilen): arka sıra y=33 → MH1 (38), MH2 (105), MH3 (191); orta sıra y=60 → MH4 (38), MH5 (206,5). Parçalara ≥2 mm, DRC 0. Öncesi `05_vida-delikleri-oncesi.kicad_pcb`. Freerouting denemesi `deney/v2.3.4-deney_freerouting2_2026-12-01/` (net sınıfları fr.kicad_pro'dan: 2,0/2,5 iz, 0,8 boşluk; asıl projede net sınıfı hâlâ varsayılan 0,2/0,2). Freerouting 2.6.0 hatası: kesirli place koordinatı (C7) NegativeArraySizeException → hiçbir yol çizilmiyor; yonlendir.py artık koordinatları yuvarlıyor. Başsız deneme: 1 açık, 10 ihlal.

**01.12 ~23:05, Freerouting + küçük kaydırma denemesi (kopya `deney/v2.3.4-deney_freerouting2_2026-12-01/`):** Freerouting 2.6 "necked retry" sığmayan ağları 0,15 mm çiziyordu (önceki "1 açık" sahte) → `~/.config/freerouting/freerouting.json` router.automatic_neckdown=false (yedek .yedek-2026-12-01). Tek 2,0 mm sınıf: 22 açık; anahtar bölgeleri alt yüzde açılınca 20; ≤3 mm kaydırma döngüsü (`kaydir/kaydir.py`, arayüzsüz `--gui.enabled=false`) → 17 açık + 7 GND adası, 6 parça kaydı (R14, C5, R26, C10, R31, C16). Sonuç `kaydirilmis_yollu.kicad_pcb`. Kalan düğüm: U1 çevresi 7 açık, sağ blok 7. Kullanıcı: "olmazsa zaten elle çizicem".

**01.12 23:30:** Kullanıcı elle yol çizmeye başladı (23:28 kayıt, 115 yol parçası). Anahtar bölgeleri (SW1 + GÜÇ) yalnız F.Cu yapıldı, GND kaplama yeniden dolduruldu; yollar korunmuş. Öncesi `06_anahtar-bolgeleri-oncesi.kicad_pcb`.

**02.12 ~00:40, onarım denemesi (kopya `deney/v2.3.5-deney_onarim_2026-12-02/`, asıl dosyaya dokunulmadı):** Kullanıcının 00:05 çizimi (172 iz, hepsi F.Cu 0,2 mm; yedek `07_elle-yollar-ince-ust-yuz.kicad_pcb`) B.Cu'ya alınıp 2,0/2,5 yapıldı → 48 çakışma; çakışan pedden-pede zincirler silindi (106 iz kaldı, `temiz_106.kicad_pcb`), eksikler Freerouting ile (kalanlar sabit). U1 DIP bacak aralığında 2,0 mm iz 0,8 boşluğa sığmıyor (0,74) → Freerouting daraltma 1,5 mm'ye izin (freerouting.json neck_width_um=1500, automatic_neckdown=true). Sonuç `n15.kicad_pcb`: 3 açık (V12 ana hat, RV2–RV3, J2.S), 10 GND adası, DRC'de yalnız MH5–F1 çakışması. Sorun: Freerouting bazı ağları baştan sona 1,5 mm çizdi (C10 168 mm, TDA çıkışı C25-Pad1 110 mm, hoparlör TB2 93 mm, V2/V3). KiCad SES içe aktarma mevcut izleri siliyor → `ses_ekle.py` ile ekleniyor.

**02.12 ~00:50:** Kullanıcının 00:05 çizimi (172 F.Cu 0,2 mm iz) bağımsız etkileşimli Claude oturumunda inceleniyor (1. çalışma alanı, kitty "Bağımsız kart incelemesi"). Paket `deney/v2.3.6-deney_bagimsiz-inceleme_2026-12-02/inceleme/` (brif `araclar/BRIF_elle.md`), rapor `RAPOR.md` olarak oraya yazılacak; oturum açık kalıyor.

**02.12 ~00:55:** Kullanıcının isteğiyle elle-cizilen'deki 172 izin hepsi B.Cu'ya alındı, güç ağları 2,5 mm, diğerleri 2,0 mm; kaplama dolduruldu. DRC: 11 kısa devre, 37 boşluk, 15 maske köprüsü, 4 açık sinyal, 7 GND adası, MH5–F1 çakışması. Öncesi (00:22 kaydı) `08_kalinlastirma-oncesi_0022.kicad_pcb`.

**02.12 ~01:25:** Kullanıcı kararı: 2,5 mm çok kalın, **bütün izler 2,0 mm** (güç dahil). elle-cizilen'de 172 B.Cu izin hepsi 2,0 yapıldı. DRC: 7 kısa devre, 35 boşluk, 13 maske köprüsü, 4 açık sinyal, 7 GND adası, MH5–F1. Öncesi `09_tumu-2mm-oncesi_0122.kicad_pcb`.

**02.12 ~01:15 bağımsız inceleme raporu hazır:** `deney/v2.3.6-deney_bagimsiz-inceleme_2026-12-02/inceleme/RAPOR.md` (00:05 kaydı, güç 2,5 mm kuralıyla). Önerileri uygulanmış doğrulama kopyası `calisma/k8.kicad_pcb` (+ `oneriler8.py`, `k8s.png`). Yarın kullanıcıyla birlikte okunacak.

**02.12 21:11:** elle-cizilen (13:24 kaydı, sha256 `e08ccff6…`) kullanıcının flaşına (sandisk, exFAT) `dumble_kart_2026-12-02/` olarak kopyalandı, DRC raporu ile. Açıklar: C5.2 GND, C24.2 GND, R27.1 (C25-Pad1).

**02.12 21:15 düzeltme:** Flaşa yanlışlıkla elle-cizilen (13:24, düzeltme öncesi) atılmıştı. Kullanıcının asıl son kaydı `deney/v2.4.3_KULLANICI-duzeltme-0212b_2026-12-02/` (13:45, sha256 `91a3b7c0…`, DRC 0 ihlal, 2 açık: TR1.2 GND, U2.4 C25-Pad1). Flaştaki `dumble_kart_2026-12-02/` bununla değiştirildi. NOT: elle-cizilen hâlâ düzeltme öncesi halde.

**02.12 ~21:40:** Kopya `deney/v2.5.0_E7-KAYNAK_0212c_2026-12-02/` = 0212b (13:45) + Eco1.User etiketleri: T1 (TR1.2 açık GND ucu, sağda TR1.3 GND), T2 (U2.4 ↔ R27.1, C25-Pad1). Kullanıcı 0 ohm atlama dirençlerini kendisi koyacak. (`deney/v2.4.4-deney_atlamali-yarim_2026-12-02/` yarım kalmış deneme, kullanılmayacak.)

**02.12 ~22:00:** Kullanıcı etiketleri istemedi → `deney/v2.5.0_E7-KAYNAK_0212c_2026-12-02/` yeniden 0212b (13:45) yapıldı, etiket yok; kartın altına (y=136) iki 0R direnç eklendi, board_only, ikisi de açık ağa bağlı: R32 GND (TR1.2 açığı), R33 Net-(C25-Pad1) (U2.4↔R27.1). Yerleri kullanıcı elle verecek.

**02.12 ~23:15:** 0212c, kullanıcının 23:13 kaydı: kullanıcı R32/R33 dahil yolları kendisi çizdi (TR1, F1, MH5 kaydı; MH3 kart dışına 220/34,9). Claude: R32/R33 (jumper_pad_groups "1" "2") atlama olarak işaretlendi, 9 ince/F.Cu kalıntı silindi. DRC: 0 açık; 3 boşluk (R33.1–V12 0,42/0,74, Q1-S–Q1-D 0,68), MH5 kenar 0,8, TB1 termal 1 kol, 8 silk. Öncesi `yedekler/ara-anlar_v2.4-v2.5_2026-12-02/0212c_atlama-ve-temizlik-oncesi_*.kicad_pcb`.

**02.12 ~23:30:** 0212c kalan uyarılar düzeltildi → DRC (tüm önem dereceleri) 0 ihlal, 0 açık. R33 (186,4/37,94)→(186,4/38,12); üstteki V12 yatay parçası y 34,72→34,42 (uçlar 182,53 ve 188,49); Q1-D yolunun R4 ötesine taşan ucu 59,34→58,42; MH5 x 207,2→206,95; TB1.2 kaplamaya tam bağlantı (termal yerine); R32/R33 silk çizimi R1 ile aynı yapıldı. Öncesi `yedekler/ara-anlar_v2.4-v2.5_2026-12-02/0212c_kalan-uyarilar-oncesi_*.kicad_pcb`.

**02.12 ~23:40:** MH3 kart dışından (220/34,9) karta alındı: (194,2/32,8), eski yeri 191/33; yazısı deliğin altına (194,2/37,9). DRC (hepsi) 0/0. Öncesi `yedekler/ara-anlar_v2.4-v2.5_2026-12-02/0212c_MH3-oncesi_*.kicad_pcb`.

**02.12 23:29:** Flaştaki `dumble_kart_2026-12-02/` silinip yerine 0212c son hali (sha256 `57acd4b4…`, DRC 0/0, MH3 dahil) kondu.

**02.12 ~23:35:** Son hal (0212c, 23:29) bağımsız etkileşimli Claude oturumunda test ediliyor (1. çalışma alanı, kitty "Bağımsız kart incelemesi (son hal)"). Paket `deney/v2.5.0-deney_bagimsiz-inceleme_2026-12-02/inceleme/` (BRIF.md, drc.json, erc.json, sema.pdf, pedler.tsv, ag_iz_genislikleri.tsv, görseller); rapor `RAPOR.md` olarak oraya yazılacak.

**03.12 ~00:40:** Bağımsız rapor (`deney/v2.5.0-deney_bagimsiz-inceleme_2026-12-02/inceleme/RAPOR.md`) + kullanıcının lazer/boya sorusu okundu. Düzeltilmiş kopya `deney/v2.5.1_rapor-duzeltme-0312d_2026-12-03/` (ayrıntı DEGISIKLIKLER.md): kenar kuralı düzeltildi, pot izleri 0,2 istisna, kaplama kenarı 0,5, GND teli pedleri G1–G3, R33 tel köprü, yinelenen iz silindi, Q1 silk notu. DRC 0/0. Flaşta hâlâ 0212c (57acd4b4…).

**03.12 ~00:55:** Ortak model `deney/v2.6.0_E8-KAYNAK_ortak-0312e_2026-12-03/` = 0312d + inceleyicinin Y toprak önerisi (C6 U2 yanına, W1–W3 düz GND telleri ≤25 mm, G10–G15), DRC 0/0. Flaş çıkarıldı, flaşta hâlâ 0212c.

**03.12 ~01:00:** İnceleyici 0312e için ONAY verdi (itiraz yok).

**03.12 akşam:** iki bağımsız puanlama (F1, F2). Flaş (SanDisk Cruzer Blade, etiket `sandisk`) takıldı: `dumble_kart_2026-12-02/amfi_yeni.kicad_pcb` sha256 `57acd4b4…` = E7, yani flaştaki kart kullanıcının son el çizimi (Claude'un küçük düzeltmeleri dahil). Ardından yeniden adlandırma (F4) ve kopyalar (F3).

**04.12 ~02:00, E9 = v2.5.2:** `yedekler/v2.5.2_E9_E7-C6-U2-yanina_iki-bagimsiz-incelemede-1_2026-12-04/` = E7 + yalnız C6 U2 yanına (192,6/52,8). Başka hiçbir şey değişmedi; kaplama 2 parça (E7 ile aynı), DRC 0/0/0. İki bağımsız kör incelemede de önerilen kart (`degerlendirme/E7-E8_olcum_2026-12-03/`).
