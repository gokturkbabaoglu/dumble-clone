# elle-ortak-0312e — tasarım oturumu + bağımsız inceleyici ortak modeli (03.12)
Kaynak: 0312d (kenar/kaplama kuralları, R33 tel köprü, Q1 notu, FPID, yinelenen iz silme aynen geçerli).
Toprak çözümü inceleyicinin "Y" önerisi (calisma/ortak/ONERI.md), tasarım oturumunca bağımsız DRC + tel/courtyard kontrolüyle doğrulandı:
- G1–G3 ve uzun çapraz teller kaldırıldı.
- C6 (100 nF, V12–GND): (120,5/38,82) → (192,6/52,8) rot180; ped 1 V12 dikey izinin üstünde, U2'ye V12 yolu ≈89 → ≈23 mm. İz değişikliği yok.
- Üç düz GND teli (≤25 mm, üstten), uç pedleri board_only Ø3,0 / delik 1,15, kaplamaya TAM bağlantı:
  W1 G10 (172,0/50,2) – G11 (196,8/50,2) 24,8 mm yatay
  W2 G12 (161,2/48,2) – G13 (179,2/48,2) 18,0 mm yatay
  W3 G14 (136,4/32,2) – G15 (136,4/51,8) 19,6 mm dikey
  Hiçbir tel parça courtyard'ının üstünden geçmiyor. Eco1.User'da çizili ve etiketli.
- R15 yazısı G15'ten uzaklaştırıldı.
Kaplama eşdeğer yol (inceleyici ölçümü, 0212c → 0312e): U2.3→TB2.2 161→54, →TB1.2 179→72, →C1.2 185→47, →C24.2 102→20, →C23.2 79→32, →C21.2 70→36, →C6.2 156→19 mm.
DRC (şema eşliği, tüm önem dereceleri): 0 ihlal, 0 açık.
- İnceleyici ONAY (03.12): eşdeğer mm değerleri aynı, DRC 0/0/0, eski C6 yeri sorunsuz. Montaj notu: her G pedine tek tel (0,5 mm² yeterli); W1 G13 pedinin 0,5 mm yanından geçer, tel lehim noktasına bastırılmasın; Eco1 etiketleri için montaj çıktısı alınabilir.
