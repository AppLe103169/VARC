#global kütüphaneler
import tkinter as tk
import sunucu
import threading
import sozluk

def giris_ekrani():

    giris = tk.Tk()
    giris.title("giriş")
    giris.geometry("300x300")

    kullanici_adi_label = tk.Label(giris, text="kullanıcı adı", font="Ariel")
    kullanici_adi_label.place(x=60, y=20)

    kullanici_adi = tk.Entry(giris, font="Ariel", width=15)
    kullanici_adi.place(x=60, y=50)

    lobi_kod_label = tk.Label(giris, text="lobi kodu", font="Ariel")
    lobi_kod_label.place(x=60, y=90)

    lobi_kod = tk.Entry(giris, font="Ariel", width=15)
    lobi_kod.place(x=60, y=120)



    anahtar_kelime_label = tk.Label(giris, text="anahtar kelime", font="Ariel")
    anahtar_kelime_label.place(x=60, y=150)

    anahtar_kelime = tk.Entry(giris, font="Ariel", width=15)
    anahtar_kelime.place(x=60, y=180)

    bilgiler = {}
    
    def katıl():
        bilgiler["kullanıcı_adi"] = kullanici_adi.get()
        bilgiler["lobi_kod"] = lobi_kod.get()
        bilgiler["anahtar_kelime"] = anahtar_kelime.get()
    
        giris.destroy()

    katıl_but = tk.Button(giris, text="katıl", command=katıl)
    katıl_but.place(x=60, y=240)

    giris.mainloop()
    return bilgiler



bilgi = giris_ekrani()

sozluk.bıc["nickname"] = bilgi["kullanıcı_adi"]
sozluk.bıc["lobi_kod"] = bilgi["lobi_kod"]
sozluk.bıc["anahtar_kelime"] = bilgi["anahtar_kelime"]
sozluk.bıc["mesaj"] = ""


def client_ekrani():
    #çalıştırılacak olan fonksiyonları import ettik
    
    import sifreleme
    

    #sunucuya gönderilecek bilgileri paketledim
    

    

    #kodlarda sadelik için değişkenleri oluşturdum
    lobi_kod = bilgi["lobi_kod"]
    anahtar_kelime = bilgi["anahtar_kelime"]
    anahtar = sifreleme.anahtar_olustur(anahtar_kelime)
    
    client = tk.Tk()
    client.title(lobi_kod)
    client.geometry("500x500")

    mesaj_git = tk.Entry(client, font="Ariel", width=37)
    mesaj_git.place(x=10,y=450)

    gonder_but = tk.Button(client,text="gönder" , command=lambda: mesaj_gönder(mesaj_git.get()))
    gonder_but.place(x=410, y=450)

    tüm_mesajlar = tk.Text(client, font="Ariel", width=52, height=10)
    tüm_mesajlar.place(x=12, y=10)
    tüm_mesajlar.config(state="disabled")

    


    def mesaj_gönder(mesaj):
        a = 0
        sozluk.bıc["mesaj"] = sifreleme.sifrele(mesaj_git.get(), anahtar)
        
        
        tüm_mesajlar.config(state="normal")
        tüm_mesajlar.insert(tk.END, sozluk.bıc["nickname"] + ": " + sifreleme.sifre_coz(sozluk.bıc["mesaj"], anahtar) + "\n")
        tüm_mesajlar.see(tk.END)
        while a == 100:
            sunucu.mesaj = sozluk.bıc["mesaj"]
            a +=1
        print(sunucu.mesaj)
        tüm_mesajlar.config(state="disabled")
        mesaj_git.delete(0, tk.END)
        
        
    client.mainloop()

t1 = threading.Thread(target=client_ekrani)
t2 = threading.Thread(target=sunucu.test)

import sozluk




t1.start()
t2.start()







