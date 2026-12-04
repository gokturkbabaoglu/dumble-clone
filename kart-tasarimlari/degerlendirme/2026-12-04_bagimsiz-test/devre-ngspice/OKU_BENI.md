# ngspice devresi (E11 netlistinden, Micro-Cap dosyası kullanılmadan)

    python3 parse_net.py ../../../../guncel/1_v2.5.5_E11_E9-vida-delikleri-easter-egg/netlist.net kicad.json
    python3 gen.py > amfi_kicad_ngspice.cir
    ngspice -b amfi_kicad_ngspice.cir

`models.lib`: `simulasyonlar-microcap/model/amp_models_v4.lib` modellerinin ngspice'a uyarlanmış hâli (BF245B, LM386EE, TDA2003_DS). Hazır üretilmiş `amfi_kicad_ngspice.cir` de klasörde. Sonuçlar ve yorum: `../DEVRE_TESTI_ngspice.md`.
