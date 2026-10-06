sifrelenmis_metin = ""

def sifrele():
    from uygulama import mesaj_git
    from uygulama import anahtar_kelime

    mesaj = mesaj_git.get()
    anahtar_deg = anahtar_kelime.get()
    deger = 0
    for alp in anahtar_deg:
        deger = ord(alp) + int(deger)

    sifrelenmis_metin = ""
    for harf in mesaj:
        new_harf = ord(harf) + int(deger)
        new_metin = chr(new_harf)
        sifrelenmis_metin += new_metin
    print(sifrelenmis_metin)


def sifre_coz():
    from uygulama import anahtar_kelime

    metin = sifrelenmis_metin
    anahtar_deg = anahtar_kelime.get()
    deger = 0
    for alp in anahtar_deg:
        deger = ord(alp) + int(deger)

    cozulmus_metin = ""
    for harf in metin:
        new_harf = ord(harf) - int(deger)
        new_metin = chr(new_harf)
        cozulmus_metin += new_metin    