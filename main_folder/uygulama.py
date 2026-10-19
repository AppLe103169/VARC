import tkinter as tk
import sunucu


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

    sonuc = {}    
    nick = {}
    key = {}

    def katıl():
        print("kullanıcı adı:", kullanici_adi.get())
        print("lobi kodu:", lobi_kod.get())
        print("anahtar kelime:", anahtar_kelime.get())
        nick["kullanıcı adı"] = kullanici_adi.get()
        key["anahtar kelime"] = anahtar_kelime.get()
        sonuc["kod"] = lobi_kod.get()
        giris.destroy()

    katıl_but = tk.Button(giris, text="katıl", command=katıl)
    katıl_but.place(x=60, y=240)

    giris.mainloop()
    return sonuc.get("kod", "")
    return nick.get("kullanıcı adı", "Bilinmeyen Kullanıcı")
    return key.get("anahtar kelime", "Bilinmeyen Anahtar Kelime")




def client_ekrani(lobi_kod):
    
    client = tk.Tk()
    client.title(lobi_kod)
    client.geometry("500x500")

    mesaj_git = tk.Entry(client, font="Ariel", width=40)
    mesaj_git.place(x=10,y=450)

    gonder_but = tk.Button(client,text="gönder" , command=lambda: mesaj_göster(mesaj_git.get(), nick))
    gonder_but.place(x=400, y=450)

    tüm_mesajlar = tk.Text(client, font="Ariel", width=52, height=10)
    tüm_mesajlar.place(x=12, y=10)

    
    def mesaj_göster(mesaj, nick):
        tüm_mesajlar.insert(tk.END,nick.get()+ ": " + mesaj + "\n")
        tüm_mesajlar.see(tk.END)
    
    nick = giris_ekrani()
    if nick:
        mesaj_göster(nick)
        

    client.mainloop()

kod = giris_ekrani()
if kod:
    client_ekrani(kod)

