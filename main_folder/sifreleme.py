def sifrele(mesaj, key):
    import sozluk

    
    sozluk.sifreli["sm"] = ""
    key_deg = 0

    for alp in key:
        key_deg += ord(alp)
        print(key_deg)
        

    for harf in mesaj:
        sifrelenmis_harf = chr(ord(harf) + key_deg)
        sozluk.sifreli["sm"] += sifrelenmis_harf
    return sozluk.sifreli["sm"]
     