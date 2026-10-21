def sifrele(mesaj, key):
    sifrelenmis_mesaj = {}
    key_deg = 0

    for alp in key:
        key_deg += ord(alp)
        

    for harf in mesaj:
        sifrelenmis_mesaj["gizli_mesaj"] = ""
        sifrelenmis_harf = chr(ord(harf) + key_deg)
        sifrelenmis_mesaj += sifrelenmis_harf
    return sifrelenmis_mesaj  