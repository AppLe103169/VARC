import sozluk

sozluk.key_deg["key"] = 0

def anahtar_olustur(key):
    for alp in key:
        sozluk.key_deg["key"] += ord(alp)
        anahtar = sozluk.key_deg["key"]
        
        
    return anahtar

def sifrele(mesaj, key):
    

    
    sozluk.sifreli["sm"] = ""
    


    
        

    for harf in mesaj:
        sifrelenmis_harf = chr(ord(harf) + key)
        sozluk.sifreli["sm"] += sifrelenmis_harf
    return sozluk.sifreli["sm"]

def sifre_coz(sm, key):
    
    
    sozluk.cozulmus["mesaj"] = ""
    parcalar = sm.split("-")
    sifreli_mesaj = parcalar[0]
    fonksiyon_kodu = parcalar[1]
    print("fonksiyon kodu:", fonksiyon_kodu)

    for harf in sifreli_mesaj:
        cozulmus_harf = chr(ord(harf) - key)
        sozluk.cozulmus["mesaj"] += cozulmus_harf
    return sozluk.cozulmus["mesaj"]
    

    
    
     