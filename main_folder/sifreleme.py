
def sifrele(mesaj, anahtar_deg):
    deger = 0
    for alp in anahtar_deg:
        deger += ord(alp)

    sifrelenmis_metin = ""
    for harf in mesaj:
        new_harf = ord(harf) + deger
        new_metin = chr(new_harf)
        sifrelenmis_metin += new_metin
    return sifrelenmis_metin


def sifre_coz(metin, anahtar_deg):
    deger = 0
    for alp in anahtar_deg:
        deger += ord(alp)

    cozulmus_metin = ""
    for harf in metin:
        new_harf = ord(harf) - deger
        new_metin = chr(new_harf)
        cozulmus_metin += new_metin
    return cozulmus_metin