# E7 / E7c / E8 karşılaştırma (03–04.12)
E7c = E7 + yalnız C6 E8'deki yere (192,6/52,8): yedekler/v2.5.2_E9_E7-C6-U2-yanina_iki-bagimsiz-incelemede-1_2026-12-04, DRC 0/0/0.
GND direnç ağı (gndag.py, 0,2 mm ızgara, 35 µm): U2.3'e mΩ
- E7 : TB2 28,6  TB1 30,6  C6 22,5  C24 14,8  J1.S 33,7
- E7c: TB2 29,7  TB1 31,7  C6 4,5   C24 14,8  J1.S 33,6
- E8 : TB2 8,4   TB1 10,5  C6 4,1   C24 3,5   J1.S 17,3
Ortak empedans (1 A hoparlör/besleme): E7 ve E7c'de giriş, VOL ve R29 toprağı aynı noktada (0 fark, 0,83 mV/A); E8'de 1,7–1,85 mV/A, aralarında ≤0,16 mV/A.
Akım haritası (iz_E7.png, iz_E8.png): E7'de hoparlör dönüşü sıcak yolun (U2→C25→J2→TB2) yanında, U biçimli kanalda gidip dönüyor, yani döngü küçük. E8'de W1/W2 kısa yol açıyor; dönüş akımı sıcak yoldan ayrılıyor ve R29 bölgesinden geçiyor.
Bağımsız incelemeler (~/bagimsiz-E7-E8-2026-12-03/inceleme1,2; anahtar ABC_ANAHTAR_2026-12-03.txt) kota yüzünden çalışmadı; yeniden başlatılacak.

## Bağımsız sonuçlar (04.12 ~01:40), A=E7c B=E8 C=E7
- İnceleme 1 (genel, kör): A 86, B 81, C 79 → A'yı üret. Teller duyulmaz fark; W1 R33 pedine 0,12 mm (kısa devre riski).
- İnceleme 2 (elektriksel): elektriksel olarak B > A > C ama A–B farkı duyulmaz (yalnız regülesiz trafolu adaptörde uğultu ~7 mV / ~2 mV tepe). Öneri: A + U2.5–U2.3 arasına bakır yüzde 100 nF 1206 + E8'in DRU kenar düzeltmesi. Tel alt kümeleri (yalnız W2+W3 vb.) kötüleştiriyor; tel kullanılacaksa üçü birden. W1 hoparlör döngüsünü 587→951 mm² büyütüyor (benim haritamla aynı).
