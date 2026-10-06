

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