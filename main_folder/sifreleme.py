import sozluk

sozluk.key_deg["key"] = 0

def sifrele(mesaj, key):
    

    
    sozluk.sifreli["sm"] = ""
    


    for alp in key:
        sozluk.key_deg["key"] += ord(alp)
        print(sozluk.key_deg)
        

    for harf in mesaj:
        sifrelenmis_harf = chr(ord(harf) + sozluk.key_deg["key"])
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
    

    
    
     