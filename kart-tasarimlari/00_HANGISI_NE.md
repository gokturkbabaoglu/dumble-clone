# Hangisi ne? (2026-12-04)

**Ana dizin (`~/Projects/dumble-clone/`):**
- `guncel/`: **en güncel kartlar ve güçlü adaylar (kopya)**: E11, E12, E10 (easter egg'li, flaşta), v12-final, v7, v14.
- `bakir-gorseli/`: B.Cu easter egg görselleri (kırık sap Les Paul).
- `kart-tasarimlari/`: süren çalışma: elle kartın bütün dönüm noktaları (v2.x, `yedekler/`), ana şematik v0.5.0, deneyler, araçlar, notlar (bu dosya).
- `eski/`: eski kart sürümleri: v0.1–v0.4 ve bütün v1.x otomatik kartlar.
- `simulasyonlar-microcap/`: devre simülasyonları. `parca-gorselleri/`: jak/anahtar/soğutucu çizimleri.

Bütün kart klasörleri sürüm numarasıyla adlandırıldı. Klasör adında eski adı da duruyor (ör. `v1.12.1_oto-v12-final_…`). Her klasörün içinde `SURUM_NOTU.txt` var: ne olduğu, kim yaptı, tarih, puanları.

**Numaralandırma**
- **v0.x**: eski dönem kartları (v0.1.0–v0.4.0) ve **ana şematik kaynağı v0.5.0** (`v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/`; eskiden `guncel/kicad/`). Bütün kartlar bu şematikten üretildi.
- **v1.x**: Claude'un otomatik kartları (27.11–01.12). Sürüm numarası eski v-numarasıyla aynı: v12 → v1.12.0, v12-final → v1.12.1.
- **v2.x**: elle çizilen kart (30.11–04.12). E1…E12 dönüm noktaları bu hatta.
- Adındaki **KULLANICI**: senin elle yaptığın hal. **CLAUDE**: Claude'un hali. **ORTAK**: senin kartın üstüne Claude ve inceleyicinin düzeltmeleri.

## En güncel kartlar (04.12, flaştakiler)

Üçü de: kullanıcının elle taşıdığı vida delikleri (MH2 109,1/32,9, MH4 38,1/74,7) + B.Cu easter egg (kırık sap Les Paul + GND'ye oyulmuş "hope this outlives / ur guitar", grup `kirik_gitar_easter_egg`; betik `araclar/easter_egg/`). Başka hiçbir şey tabanından farklı değil. DRC 0/0. Flaşta (sandisk) bu üçü var.

| | Sürüm | Nerede | Tabanı |
|---|---|---|---|
| ★★ | **v2.5.5 = E11** | `yedekler/v2.5.5_E11_E9-vida-delikleri-easter-egg_2026-12-04/` | **E9 = v2.5.2** (E7 + C6 U2'nin yanında). İki bağımsız kör incelemede de önerilen kart (86; E8 81, E7 79). **Üretim adayı.** |
| ★ | **v2.6.1 = E12** | `yedekler/v2.6.1_E12_E8-vida-delikleri-easter-egg_2026-12-04/` | **E8 = v2.6.0** ortak model (C6 U2 yanında, 3 kısa GND teli W1–W3, kenar kuralı). |
| ★ | **v2.5.4 = E10** | `yedekler/v2.5.4_E10_E7-vida-delikleri-easter-egg_2026-12-04/` | **E7 = v2.5.0** senin son el çizimin. Vida deliklerini bu kartta elle taşıdın. |

### Tabanlar (easter egg'siz, değişmedi)

| Sürüm | Nerede | Ne |
|---|---|---|
| v2.5.0 = E7 | `yedekler/v2.5.0_E7_KULLANICI-son-el-cizimi_FLAS_2026-12-02/` | Senin son el çizimin = 02–04.12 flaştaki hal (sha256 `57acd4b4`). DRC 0/0. |
| v2.5.2 = E9 | `yedekler/v2.5.2_E9_E7-C6-U2-yanina_iki-bagimsiz-incelemede-1_2026-12-04/` | E7 + yalnız C6 U2'nin yanına. Rapor: `degerlendirme/E7-E8_olcum_2026-12-03/`. |
| v2.6.0 = E8 | `yedekler/v2.6.0_E8_ORTAK-MODEL_iki-incelemede-1_2026-12-03/` | E7 + düzeltmeler. İki bağımsız incelemede de 1. |

E11, E12, E10 ve güçlü adayların kopyaları: **`../guncel/`** (ana dizindeki `guncel/` klasörü).

## Bağımsız puanlar (03.12)

| Sürüm | Eski ad | 1. inceleme (kriterli) | Kör inceleme (kriter yok, Falcon 2 lazer) |
|---|---|---|---|
| v2.6.0 | E8 | 73,9 (1.) | 82,4 (1.) |
| v2.5.0 | E7 | 65,5 (3.) | 79,8 (2.) |
| v1.7.0 | v7 | 49,9 (7.–8.) | 69,1 (3.) |
| v1.6.0 | v6 | 49,9 (7.–8.) | 68,5 (4.) |
| v1.5.0 | v5 | 49,1 (11.) | 66,7 (5.) |
| v1.4.0 | v4 | 49,7 (9.) | 64,6 (6.) |
| v1.12.0 | v12 | 57,1 (6.) | 64,1 (7.) |
| v1.14.0 | v14 | 61,2 (4.) | 63,6 (8.) |
| v1.12.1 | v12-final | 67,2 (2.) | 61,8 (9.) |
| v1.13.0 | v13 | 60,5 (5.) | 60,7 (10.) |
| v1.7.1 | k16_r4 | 49,5 (10.) | elendi, 1 açık |
| v1.7.2 | k16_r7 | 47,8 (12.) | elendi, 2 açık |
| v1.15.0 | v15 | 40,4 (13.) | elendi, 11 açık |

Raporlar: `degerlendirme/PUANLAMA_2026-12-03.md`, `degerlendirme/KOR_PUANLAMA_2026-12-03.md` (kör numaraların karşılığı `KOR_ANAHTAR_2026-12-03.txt`).
Not: v1.4.0–v1.7.0'ın "DRC 0" sonucu sahte (kural dosyasındaki "Termal kol" kuralı özel kuralları kapatıyor); gerçekte 0,6 mm boşluklar var. v1.10.0'dan itibaren düzeltildi.

## Bütün sürümler

### v1: otomatik (Claude) — hepsi `../eski/` altında
| Sürüm | Klasör | Kısaca |
|---|---|---|
| v1.1.0 | `../eski/v1.1.0_oto-v1_ilk-gecerli_2026-11-27/` | İlk geçerli otomatik kart, 185×96 |
| v1.2.0 | `../eski/v1.2.0_oto-v2_2026-11-27/` | v1 düzeltmeleri |
| v1.3.0 | `../eski/v1.3.0_oto-v3_2026-11-27/` | Q1 etiketleri, tel tablosu |
| v1.4.0 | `../eski/v1.4.0_oto-v4_bogulma-cozuldu_2026-11-28/` | Boğulma çözüldü, 19 tel |
| v1.5.0 | `../eski/v1.5.0_oto-v5_2026-11-28/` | Kaplama kenardan 1 mm içeri |
| v1.6.0 | `../eski/v1.6.0_oto-v6_2026-11-28/` | Güç katı yeniden yerleşti |
| v1.7.0 | `../eski/v1.7.0_oto-v7_185x96-son-tam_2026-11-28/` | 185×96'nın son tam bağlı kartı |
| v1.7.1 | `../eski/v1.7.1_oto-k16-r4_185x96-yeni-kurallar_2026-11-28/` | Yeni kurallarla 185×96 en iyi (1 açık) |
| v1.7.2 | `../eski/v1.7.2_oto-k16-r7_185x96-yeni-kurallar_2026-11-28/` | Yeni kurallarla 185×96 ikinci (2 açık) |
| v1.8.0 | `../eski/v1.8.0_oto-v8_185x116-yeni-kurallar_2026-11-28/` | Yeni kurallar, kart 185×116 |
| v1.9.0 | `../eski/v1.9.0_oto-v9_2026-11-28/` | Güç kat GND telleri |
| v1.10.0 | `../eski/v1.10.0_oto-v10_dru-duzeltmesi_2026-11-28/` | Sahte DRC sorunu düzeltildi |
| v1.11.0 | `../eski/v1.11.0_oto-v11_2026-11-28/` | Hoparlör dönüşü |
| v1.12.0 | `../eski/v1.12.0_oto-v12_ilk-GECTI_2026-11-28/` | İlk GEÇTİ alan kart |
| v1.12.1 | `../eski/v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/` | Otomatiklerin en temizi, ev-baskisi/ hazır |
| v1.13.0 | `../eski/v1.13.0_oto-v13_sinyal-akisi_2026-11-30/` | Sinyal akışı düzeni, 19 tel |
| v1.14.0 | `../eski/v1.14.0_oto-v14_son-oto-aday_2026-11-30/` | Son otomatik aday, 13 tel |
| v1.15.0 | `../eski/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/` | Yarım, BIRAK |

### v2: elle çizilen kart
| Sürüm | Klasör | Kısaca |
|---|---|---|
| v2.0.0 (E1) | `yedekler/v2.0.0_E1_bos-kart-onpanel-ve-anahtar-pedleri_2026-11-30/` | Boş kart, ön panel, anahtar pedleri |
| v2.1.0 (E2) | `yedekler/v2.1.0_E2_KULLANICI-tum-parcalar-yerlesti_2026-11-30/` | Senin yerleşimin, 79 parça |
| v2.2.0 (E3) | `yedekler/v2.2.0_E3_vida-delikleri_2026-12-01/` | Sağ taraf düzeltmeleri + vida delikleri |
| v2.3.0 (E4) | `yedekler/v2.3.0_E4_KULLANICI-yollar-oncesi_2026-12-01/` | Yollardan önce senin son yerleşimin |
| v2.3.1 (E5) | `yedekler/v2.3.1_E5_CLAUDE-sag-blok-ve-kaplama_2026-12-01/` | Claude'un sağ blok önerisi |
| v2.3.0–v2.3.6 deneyleri | `deney/v2.3.*-deney_…/` | Freerouting, öneri, hizalama, onarım, inceleme denemeleri |
| v2.4.0 (E6) | `yedekler/v2.4.0_E6_KULLANICI-elle-yollar_2026-12-02/` | Senin elle yol çizimin (hatalı hal) |
| v2.4.1 | `yedekler/v2.4.1_KULLANICI-duzeltme-oncesi-1307_2026-12-02/` | Gündüz düzeltmelerinden önce |
| v2.4.2 | `deney/v2.4.2_duzeltme-0212_2026-12-02/` | Senin düzeltmen, ara kayıt |
| v2.4.3 | `deney/v2.4.3_KULLANICI-duzeltme-0212b_2026-12-02/` | Senin gündüz son kaydın, 2 açık |
| v2.4.4 deneyi | `deney/v2.4.4-deney_atlamali-yarim_2026-12-02/` | Yarım deneme, kullanılmayacak |
| **v2.5.0 (E7)** | `yedekler/v2.5.0_E7_…FLAS…/` + kaynak `deney/v2.5.0_E7-KAYNAK_0212c_2026-12-02/` | **Senin son el çizimin = flaş** |
| v2.5.0 incelemesi | `deney/v2.5.0-deney_bagimsiz-inceleme_2026-12-02/` | E7'nin bağımsız raporu |
| v2.5.1 | `deney/v2.5.1_rapor-duzeltme-0312d_2026-12-03/` | Rapor düzeltmeleri (E8'den bir önceki adım) |
| **v2.6.0 (E8)** | `yedekler/v2.6.0_E8_…/` + kaynak `deney/v2.6.0_E8-KAYNAK_ortak-0312e_2026-12-03/` | **Ortak model** |
| **v2.5.2 (E9)** | `yedekler/v2.5.2_E9_…/` | E7 + C6 U2'nin yanına (04.12) |
| v2.5.3 deneyi | `deney/v2.5.3-deney_E9-C6-GND-ped-tam-baglanti_2026-12-04/` | Kör testte E9/E8'i geçemedi, taşınmadı |
| **v2.5.4 (E10)** | `yedekler/v2.5.4_E10_…/` | E7 + vida delikleri + easter egg (04.12) |
| **v2.5.5 (E11)** | `yedekler/v2.5.5_E11_…/` | E9 + vida delikleri + easter egg (04.12) |
| **v2.6.1 (E12)** | `yedekler/v2.6.1_E12_…/` | E8 + vida delikleri + easter egg (04.12) |
| çalışma | `v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324/` | KiCad'in çalışma klasörü (.history burada). **İçerik eski** (02.12 13:24) |
| ara anlar | `yedekler/ara-anlar_v2.*/` | Tek dosyalık ara kayıtlar |

### v0: eski dönem
`../eski/v0.1.0_eski-kart-v1_2026-11-09/`, `../eski/v0.2.0_eski-kart-v2-v3_2026-11/`, `../eski/v0.4.0_eski-kart-v4_kicad-185x96_2026-11-15/`; ana şematik `v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/` (v0.5.0; eskiden `guncel/kicad/`, araçlar artık bu yola bakıyor). Eski dönemin açıklaması: `../eski/README.md`.

### Diğer
- `deney/v1-oto-akis-denemeleri_2026-11-27_12-01/`: otomatik akışın yüzlerce ara denemesi (k8…k17, h*, sa*, gece, adim2–4 …), adları araçların verdiği kısaltmalar; açıklama içindeki `OKU_BENI.txt` ve `DURUM.md`.
- `deney/v1.15.0-deney_oto-akis-turu_2026-12-01/`: v1.15.0'ı üreten otomatik tur. `deney/v2.*`: elle kartın deneyleri ve çalışma kaynakları.
- `../eski/v1-oto-deney-ozetleri/`: otomatik deneme turlarının özet tabloları (git'te).
- `araclar/`: otomatik akış betikleri (ana şematik ve parça görselleri yolları güncellendi; deney/ klasör adları eski).
- `degerlendirme/`: iki bağımsız puanlama raporu.
- Geri alma: bu düzen git'e işlendi (03.12), önceki hallere git geçmişinden dönülebilir. Yerel geri alma betikleri ve kayıtları: `YENIDEN_ADLANDIRMA_2026-12-03.md`, `DUZEN2_2026-12-03.md` (yalnız eski/ taşımasından önceki duruma göre çalışır).
