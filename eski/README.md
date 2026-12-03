# Eski kart sürümleri (arşiv)

Bu klasördeki kartlar artık kullanılmıyor, yalnız geçmiş için duruyor. Her klasörün içinde `SURUM_NOTU.txt` (ne olduğu, tarih, kim yaptı, varsa bağımsız puanları) var.

- **En güncel kartlar:** [`../guncel/`](../guncel/OKU_BENI.txt) (E8 = v2.6.0 ortak model, E7 = v2.5.0 kullanıcının son el çizimi ve güçlü adaylar).
- **Ana şematik kaynağı:** [`../kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/`](../kart-tasarimlari/v0.5.0_kart-v5_ANA-SEMATIK-kaynagi_2026-11-19/).
- **Bütün sürümlerin rehberi:** [`../kart-tasarimlari/00_HANGISI_NE.md`](../kart-tasarimlari/00_HANGISI_NE.md).

Numaralandırma: **v0.x** eski dönem (Kasım başı, elle ve kendi Python araçlarıyla), **v1.x** Claude'un otomatik kartları (27.11–01.12, numara eski v-numarasıyla aynı: v12 → v1.12.0, v12-final → v1.12.1). v2.x (elle çizilen kart) `../kart-tasarimlari/yedekler/` altında.

| Sürüm | Klasör | Ne |
|---|---|---|
| v0.1.0 | [`v0.1.0_eski-kart-v1_2026-11-09/`](v0.1.0_eski-kart-v1_2026-11-09/) | Ilk kart v1 ve ilk alisveris listesi. Potlar/jaklar kabloyla paneldeydi. Kullanilmiyor, yalniz gecmis. |
| v0.2.0 | [`v0.2.0_eski-kart-v2-v3_2026-11/`](v0.2.0_eski-kart-v2-v3_2026-11/) | Kart v2 (165x114, 7 kopru) ve v3 taslagi (185x114, 8 kopru), kendi Python araclari. JP1 burada eklendi. Kullanilmiyor. |
| v0.4.0 | [`v0.4.0_eski-kart-v4_kicad-185x96_2026-11-15/`](v0.4.0_eski-kart-v4_kicad-185x96_2026-11-15/) | Ilk KiCad + Freerouting karti (185x96, GND dolgusu, 2 kopru). Ev aşındırmasında sorun cikti. Kullanilmiyor. |
| v1.1.0 | [`v1.1.0_oto-v1_ilk-gecerli_2026-11-27/`](v1.1.0_oto-v1_ilk-gecerli_2026-11-27/) | Ilk gecerli otomatik kart, 185x96. Tavlama + Freerouting. Inceleme: KRITIK (Q1 bacak sirasi). |
| v1.2.0 | [`v1.2.0_oto-v2_2026-11-27/`](v1.2.0_oto-v2_2026-11-27/) | v1 + inceleme duzeltmeleri (Q1 G/S/D yazisi, ortak delikler 1,2 mm). 185x96. Inceleme: DUZELTME GEREK. |
| v1.3.0 | [`v1.3.0_oto-v3_2026-11-27/`](v1.3.0_oto-v3_2026-11-27/) | v2 bakiri + Q1 etiketleri + fiziksel tel tablosu. 185x96. |
| v1.4.0 | [`v1.4.0_oto-v4_bogulma-cozuldu_2026-11-28/`](v1.4.0_oto-v4_bogulma-cozuldu_2026-11-28/) | Bogulma ilk kez cozuldu: her ag tek genislik, damla birlesimler. 19 tel. DIKKAT: 'DRC 0' sahte ('Termal kol' kurali ozel kurallari kapatiyor), gercekte 0,6 mm bosluklar var. |
| v1.5.0 | [`v1.5.0_oto-v5_2026-11-28/`](v1.5.0_oto-v5_2026-11-28/) | v4 + kaplama kenardan 1 mm iceride. Ayni sahte DRC sorunu. |
| v1.6.0 | [`v1.6.0_oto-v6_2026-11-28/`](v1.6.0_oto-v6_2026-11-28/) | Guc kati yeniden yerlesti, V12 ve hoparlor hatti tamamen bakirda. 185x96. Ayni sahte DRC sorunu (0,6 mm bosluk). |
| v1.7.0 | [`v1.7.0_oto-v7_185x96-son-tam_2026-11-28/`](v1.7.0_oto-v7_185x96-son-tam_2026-11-28/) | 185x96'daki son tam bagli kart (v6 ile neredeyse ayni bakir). 1,5 mm ve 25 mm tel kurallarindan once. 16 tel. Ayni sahte DRC sorunu. Kor incelemede otomatiklerin en iyisi. |
| v1.7.1 | [`v1.7.1_oto-k16-r4_185x96-yeni-kurallar_2026-11-28/`](v1.7.1_oto-k16-r4_185x96-yeni-kurallar_2026-11-28/) | Yeni kurallarla 185x96'nin en iyi denemesi. TAM BAGLI DEGIL: 1 acik (R19-R20). 15 tel. 96 mm'ye donulmek istenirse buradan. |
| v1.7.2 | [`v1.7.2_oto-k16-r7_185x96-yeni-kurallar_2026-11-28/`](v1.7.2_oto-k16-r7_185x96-yeni-kurallar_2026-11-28/) | 185x96 ikinci en iyi deneme. 2 acik, 13 tel. GND bolunmus. |
| v1.8.0 | [`v1.8.0_oto-v8_185x116-yeni-kurallar_2026-11-28/`](v1.8.0_oto-v8_185x116-yeni-kurallar_2026-11-28/) | YENI KURALLAR: 1,5 mm alti bakir yok, teller tek duz parca <=25 mm. Kart 185x116'ya buyudu. |
| v1.9.0 | [`v1.9.0_oto-v9_2026-11-28/`](v1.9.0_oto-v9_2026-11-28/) | v8 inceleme duzeltmeleri: guc kati GND telleri guc teli + paralel ikinci tel. |
| v1.10.0 | [`v1.10.0_oto-v10_dru-duzeltmesi_2026-11-28/`](v1.10.0_oto-v10_dru-duzeltmesi_2026-11-28/) | 'Termal kol' kurali silindi, DRC artik gercekten 0,8 mm denetliyor (bu surumden itibaren). |
| v1.11.0 | [`v1.11.0_oto-v11_2026-11-28/`](v1.11.0_oto-v11_2026-11-28/) | v10 inceleme duzeltmeleri: hoparlor donusu cebi guc teliyle dogu GND'ye. |
| v1.12.0 | [`v1.12.0_oto-v12_ilk-GECTI_2026-11-28/`](v1.12.0_oto-v12_ilk-GECTI_2026-11-28/) | Ilk GECTI alan kart, 185x116. 16 tel, DRC 0/0/0. Izler 1,5-3,0 mm (sabit iz kuralindan once). |
| v1.12.1 | [`v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/`](v1.12.1_oto-v12-final_BASKIYA-EN-HAZIR-OTO_2026-11-29/) | Otomatiklerin baskiya en hazir olani: 3. incelemeden GECTI, 185x116,5, DRC 0/0/0, 17 tel, sabit 2,0/2,5 mm iz, ev-baskisi/ hazir. Zayif: buyuk (10x20 plakete sigmaz), 34 via, giris hatti 64-81 mm. Kullanici: 'v12 simdilik kenarda dursun'. |
| v1.13.0 | [`v1.13.0_oto-v13_sinyal-akisi_2026-11-30/`](v1.13.0_oto-v13_sinyal-akisi_2026-11-30/) | Sinyal akisi duzeni adayi, 19 tel. Inceleme: DUZELTME GEREK (TDA2003 GND'sini V12 kesiyor, yildiz GND yok). |
| v1.14.0 | [`v1.14.0_oto-v14_son-oto-aday_2026-11-30/`](v1.14.0_oto-v14_son-oto-aday_2026-11-30/) | Son otomatik aday. DRC 0/0/0, 13 tel. C6 U2'ye en yakin (14 mm). Zayif: JFET kapisi (Q1-G) 16 mm'lik telde. |
| v1.15.0 | [`v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/`](v1.15.0_oto-v15_yarim-BIRAKILDI_2026-12-01/) | E4 + Claude'un tavlamayla dizdigi sag blok + eski otomatik akis. 11 acik, 9 tel. Inceleme: BIRAK. Kullanilmiyor. |

[`v1-oto-deney-ozetleri/`](v1-oto-deney-ozetleri/README.md): otomatik deneme turlarının özet tabloları.

Dikkat: v1.4.0–v1.7.0'ın "DRC 0" sonucu yanıltıcı (kural dosyasındaki "Termal kol" kuralı özel kuralları kapatıyor); v1.10.0'dan itibaren düzeltildi.

## Eski dallar (GitHub)
Eski çalışma dalları `eski/` önekiyle, sürüm adıyla saklanıyor (ör. `eski/v0.3.0_kart-v3`). Hepsinin içeriği `main` geçmişinde de var.

## Devre geçmişi
Rev 3 (yalnız LM386, "Dumble tarzı") → Rev 4 → **Rev 5** (BF245B + LM386 + TDA2003, ISF) → RV4 DRIVE eklendi. Rev 3–4 dosyaları `eski/v0.2.0_rev5-12v-isf-amfi` dalının geçmişinde.

Eski devir raporu (v2/v3 dönemi): https://claude.ai/artifact/CqNFPdVpvteivkdLXzBCgm
