import sozluk

sozluk.key_deg["key"] = 0

def anahtar_olustur(key):
    for alp in key:
        sozluk.key_deg["key"] += ord(alp)
        print(sozluk.key_deg)
        anahtar = sozluk.key_deg["key"]
    return anahtar

def sifrele(mesaj, key):
    

    
    sozluk.sifreli["sm"] = ""
    


    
        

    for harf in mesaj:
        sifrelenmis_harf = chr(ord(harf) + key)
        sozluk.sifreli["sm"] += sifrelenmis_harf
    return sozluk.sifreli["sm"]

def sifre_coz(sm, key):
    sozluk.key_deg["key"] = 0
    sozluk.cozulmus["mesaj"] = ""
    for alp in key:
        sozluk.key_deg["key"] += ord(alp)
    for harf in sm:
        cozulmus_harf = chr(ord(harf) - sozluk.key_deg["key"])
        sozluk.cozulmus["mesaj"] += cozulmus_harf
    print(sozluk.cozulmus["mesaj"])
    return sozluk.cozulmus["mesaj"]
    

    
    
     