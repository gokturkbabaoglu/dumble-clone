# Yeniden adlandirma kaydi (2026-12-03)

Kullanicinin istegiyle butun kart klasorleri surum numarasiyla yeniden adlandirildi (v0.x eski donem, v1.x otomatik tasarim, v2.x elle cizilen kart).
Her klasore SURUM_NOTU.txt kondu. Notlardaki yollar yeni adlara cevrildi (eski halleri `.adlandirma-yedegi_2026-12-03/`).

**Geri almak icin:** KiCad'i kapat, sonra `bash kart-tasarimlari/geri_al_adlandirma_2026-12-03.sh` (dumble-clone klasorunden).
Betik: klasorleri eski adlarina dondurur (git'tekiler git mv ile), SURUM_NOTU.txt'leri ve EN-GUNCEL-VE-ADAYLAR kopyalarini siler, notlarin eski hallerini geri koyar.

| Surum | Eski yol | Yeni yol | git |
|---|---|---|---|
| v0.1.0 | `eski/v1` | `eski/v0.1.0_eski-kart-v1` | evet |
| v0.2.0 | `eski/v2_v3` | `eski/v0.2.0_eski-kart-v2-v3` | evet |
| v0.4.0 | `eski/v4_kicad_185x96` | `eski/v0.4.0_eski-kart-v4_kicad-185x96` | evet |
| v1.1.0 | `kart-tasarimlari/v1` | `kart-tasarimlari/v1.1.0_oto-v1_ilk-gecerli_2026-11-27` | evet |
| v1.2.0 | `kart-tasarimlari/v2` | `kart-tasarimlari/v1.2.0_oto-v2_2026-11-27` | evet |
| v1.3.0 | `kart-tasarimlari/v3` | `kart-tasarimlari/v1.3.0_oto-v3_2026-11-27` | evet |
| v1.4.0 | `kart-tasarimlari/v4` | `kart-tasarimlari/v1.4.0_oto-v4_bogulma-cozuldu_2026-11-28` | evet |
| v1.5.0 | `kart-tasarimlari/v5` | `kart-tasarimlari/v1.5.0_oto-v5_2026-11-28` | evet |
| v1.6.0 | `kart-tasarimlari/v6` | `kart-tasarimlari/v1.6.0_oto-v6_2026-11-28` | evet |
| v1.7.0 | `kart-tasarimlari/v7` | `kart-tasarimlari/v1.7.0_oto-v7_185x96-son-tam_2026-11-28` | evet |
| v1.8.0 | `kart-tasarimlari/v8` | `kart-tasarimlari/v1.8.0_oto-v8_185x116-yeni-kurallar_2026-11-28` | evet |
| v1.9.0 | `kart-tasarimlari/v9` | `kart-tasarimlari/v1.9.0_oto-v9_2026-11-28` | evet |
| v1.10.0 | `kart-tasarimlari/v10` | `kart-tasarimlari/v1.10.0_oto-v10_dru-duzeltmesi_2026-11-28` | evet |
| v1.11.0 | `kart-tasarimlari/v11` | `kart-tasarimlari/v1.11.0_oto-v11_2026-11-28` | evet |
| v1.7.1 | `kart-tasarimlari/deney-arsivi/185x96-en-iyi/k16_r4` | `kart-tasarimlari/deney-arsivi/185x96-en-iyi/v1.7.1_oto-k16-r4_185x96-yeni-kurallar_2026-11-28` | evet |
| v1.7.2 | `kart-tasarimlari/deney-arsivi/185x96-en-iyi/k16_r7` | `kart-tasarimlari/deney-arsivi/185x96-en-iyi/v1.7.2_oto-k16-r7_185x96-yeni-kurallar_2026-11-28` | evet |
| v1.12.0 | `kart-tasarimlari/v12` | `kart-tasarimlari/v1.12.0_oto-v12_ilk-GECTI_2026-11-28` | evet |
| v1.12.1 | `kart-tasarimlari/v12-final` | `kart-tasarimlari/v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29` | evet |
| v1.13.0 | `kart-tasarimlari/v13` | `kart-tasarimlari/v1.13.0_oto-v13_sinyal-akisi_2026-11-30` | evet |
| v1.14.0 | `kart-tasarimlari/v14` | `kart-tasarimlari/v1.14.0_oto-v14_son-oto-aday_2026-11-30` | evet |
| v1.15.0 | `kart-tasarimlari/v15` | `kart-tasarimlari/v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01` | hayir |
| v2.0.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-11-30_onpanel-ve-anahtar-pedleri` | `kart-tasarimlari/yedekler/v2.0.0_E1_bos-kart-onpanel-ve-anahtar-pedleri_2026-11-30` | hayir |
| v2.1.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-11-30_donum-noktasi-tum-parcalar-yerlesti` | `kart-tasarimlari/yedekler/v2.1.0_E2_KULLANICI-tum-parcalar-yerlesti_2026-11-30` | hayir |
| v2.2.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-01_donum-noktasi-vida-delikleri` | `kart-tasarimlari/yedekler/v2.2.0_E3_vida-delikleri_2026-12-01` | hayir |
| v2.3.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-01_donum-noktasi-yollar-oncesi` | `kart-tasarimlari/yedekler/v2.3.0_E4_KULLANICI-yollar-oncesi_2026-12-01` | hayir |
| v2.3.1 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-01_claude-sag-blok-ve-kaplama` | `kart-tasarimlari/yedekler/v2.3.1_E5_CLAUDE-sag-blok-ve-kaplama_2026-12-01` | hayir |
| v2.4.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-02_donum-noktasi-elle-yollar` | `kart-tasarimlari/yedekler/v2.4.0_E6_KULLANICI-elle-yollar_2026-12-02` | hayir |
| v2.4.1 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-02_1307_duzeltme-oncesi` | `kart-tasarimlari/yedekler/v2.4.1_KULLANICI-duzeltme-oncesi-1307_2026-12-02` | hayir |
| v2.5.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-02_donum-noktasi-son-el-cizimi-flas` | `kart-tasarimlari/yedekler/v2.5.0_E7_KULLANICI-son-el-cizimi_FLAS_2026-12-02` | hayir |
| v2.6.0 | `kart-tasarimlari/yedekler/elle-cizilen_2026-12-03_donum-noktasi-ortak-model` | `kart-tasarimlari/yedekler/v2.6.0_E8_ORTAK-MODEL_iki-incelemede-1_2026-12-03` | hayir |
| - | `kart-tasarimlari/yedekler/ara-anlar_elle-cizilen_2026-11-30` | `kart-tasarimlari/yedekler/ara-anlar_v2.1-v2.3_2026-11-30` | hayir |
| - | `kart-tasarimlari/yedekler/ara-anlar_elle-cizilen_2026-12-01` | `kart-tasarimlari/yedekler/ara-anlar_v2.3-v2.4_2026-12-01` | hayir |
| - | `kart-tasarimlari/yedekler/ara-anlar_elle-cizilen_2026-12-02` | `kart-tasarimlari/yedekler/ara-anlar_v2.4-v2.5_2026-12-02` | hayir |
| v2.3.0 deneyi | `kart-tasarimlari/deney/elle-fr` | `kart-tasarimlari/deney/v2.3.0-deney_freerouting_2026-12-01` | hayir |
| v2.3.2 deneyi | `kart-tasarimlari/deney/elle-oneri1` | `kart-tasarimlari/deney/v2.3.2-deney_claude-oneri1_2026-12-01` | hayir |
| v2.3.3 deneyi | `kart-tasarimlari/deney/elle-hizala` | `kart-tasarimlari/deney/v2.3.3-deney_hizala-sikistir_2026-12-01` | hayir |
| v2.3.4 deneyi | `kart-tasarimlari/deney/elle-fr2` | `kart-tasarimlari/deney/v2.3.4-deney_freerouting2_2026-12-01` | hayir |
| v2.3.5 deneyi | `kart-tasarimlari/deney/elle-onarim` | `kart-tasarimlari/deney/v2.3.5-deney_onarim_2026-12-02` | hayir |
| v2.3.6 deneyi | `kart-tasarimlari/deney/elle-inceleme` | `kart-tasarimlari/deney/v2.3.6-deney_bagimsiz-inceleme_2026-12-02` | hayir |
| v2.4.2 | `kart-tasarimlari/deney/elle-duzeltme-0212` | `kart-tasarimlari/deney/v2.4.2_duzeltme-0212_2026-12-02` | hayir |
| v2.4.3 | `kart-tasarimlari/deney/elle-duzeltme-0212b` | `kart-tasarimlari/deney/v2.4.3_KULLANICI-duzeltme-0212b_2026-12-02` | hayir |
| v2.4.4 deneyi | `kart-tasarimlari/deney/elle-atlamali-0212c` | `kart-tasarimlari/deney/v2.4.4-deney_atlamali-yarim_2026-12-02` | hayir |
| v2.5.0 | `kart-tasarimlari/deney/elle-acik-etiketli-0212c` | `kart-tasarimlari/deney/v2.5.0_E7-KAYNAK_0212c_2026-12-02` | hayir |
| v2.5.0 incelemesi | `kart-tasarimlari/deney/elle-inceleme-0212c` | `kart-tasarimlari/deney/v2.5.0-deney_bagimsiz-inceleme_2026-12-02` | hayir |
| v2.5.1 | `kart-tasarimlari/deney/elle-rapor-duzeltme-0312d` | `kart-tasarimlari/deney/v2.5.1_rapor-duzeltme-0312d_2026-12-03` | hayir |
| v2.6.0 | `kart-tasarimlari/deney/elle-ortak-0312e` | `kart-tasarimlari/deney/v2.6.0_E8-KAYNAK_ortak-0312e_2026-12-03` | hayir |
| v2 calisma klasoru | `kart-tasarimlari/elle-cizilen` | `kart-tasarimlari/v2-CALISMA-KLASORU_eski-hal_2026-12-02-1324` | hayir |

Ayrica eklenenler: `kart-tasarimlari/00_HANGISI_NE.md`, `kart-tasarimlari/EN-GUNCEL-VE-ADAYLAR/` (kopyalar), `guncel/kicad/SURUM_NOTU.txt` (klasor tasinmadi),
`kart-tasarimlari/degerlendirme/KOR_PUANLAMA_2026-12-03.md` ve `KOR_ANAHTAR_2026-12-03.txt`.

Dokunulmayanlar: `guncel/` (ana sematik, araclar bu yola bakiyor), `deney/` icindeki otomatik akis klasorleri (k8..k17, h*, sa*, gece, adim2-4 ...), `araclar/` betikleri.
NOT: eski otomatik betikler (araclar/) eski klasor adlarini (v12, deney/elle-... ) kullaniyor; yeniden calistirilirsa yollarin guncellenmesi gerekir.
- guncel/kicad/README.md, gen_pcb.py, gen_sch.py: eski/ klasor yollari yeni adlara cevrildi (eski halleri .adlandirma-yedegi_2026-12-03/guncel/kicad/, geri alma betigi bunlari da geri koyar).
- eski/v0.4.0…/gen_kicad.py: v2_v3 yolu yeni ada cevrildi (eski hali .adlandirma-yedegi_2026-12-03/eski/v4_kicad_185x96/).
