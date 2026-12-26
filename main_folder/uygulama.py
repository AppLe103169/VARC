#global kütüphaneler
import socket
import tkinter as tk
from tkinter import ttk
import sozluk
import threading
from PIL import Image, ImageTk

lobiler = ["lobi1", "lobi2", "lobi3"]
def giris_ekrani():
    resim = Image.open("varc_giris.jpeg")
    resim = resim.resize((300, 300), Image.LANCZOS)
    
    giris = tk.Tk()
    giris.title("Giriş")
    giris.geometry("300x300")
    giris.resizable(False, False)
    resim_tk = ImageTk.PhotoImage(resim)
    etiket = tk.Label(giris, image=resim_tk)
    etiket.place(x=0, y=0, relwidth=1, relheight=1)

    kullanici_adi_label = tk.Label(giris, text="Kullanıcı Adı", font="Ariel")
    kullanici_adi_label.place(x=60, y=20)

    kullanici_adi = tk.Entry(giris, font="Ariel", width=15)
    kullanici_adi.place(x=60, y=50)

    lobi_kod_label = tk.Label(giris, text="Lobi Kodu", font="Ariel")
    lobi_kod_label.place(x=60, y=90)

    lobi_kod = ttk.Combobox(giris, values=lobiler, state="readonly", font="Ariel", width=15)
    lobi_kod.place(x=60, y=120)



    anahtar_kelime_label = tk.Label(giris, text="Anahtar Kelime", font="Ariel")
    anahtar_kelime_label.place(x=60, y=150)

    anahtar_kelime = tk.Entry(giris, font="Ariel", width=15)
    anahtar_kelime.place(x=60, y=180)

    bilgiler = {}
    
    def katıl():
        bilgiler["kullanıcı_adi"] = kullanici_adi.get()
        bilgiler["lobi_kod"] = lobi_kod.get()
        bilgiler["anahtar_kelime"] = anahtar_kelime.get()
        print(bilgiler["lobi_kod"])
        giris.destroy()

    katıl_but = tk.Button(giris, text="Katıl", command=katıl)
    katıl_but.place(x=60, y=240)

    giris.mainloop()
    return bilgiler



bilgi = giris_ekrani()

sozluk.bıc["nickname"] = bilgi["kullanıcı_adi"]
sozluk.bıc["lobi_kod"] = bilgi["lobi_kod"]
sozluk.bıc["anahtar_kelime"] = bilgi["anahtar_kelime"]
sozluk.bıc["mesaj"] = ""


def client_ekrani():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    import sifreleme
    bg = Image.open("varc_bg.jpeg")
    bg = bg.resize((500, 500), Image.LANCZOS)
    HOST = "192.168.1.104"
        
    sock.connect((HOST, 5000))
    
    lobi_kod = bilgi["lobi_kod"]
    anahtar_kelime = bilgi["anahtar_kelime"]
    anahtar = sifreleme.anahtar_olustur(anahtar_kelime)


    
    client = tk.Tk()
    client.title("VARC " + lobi_kod)
    client.geometry("500x500")
    client.resizable(False, False)
    bg_tk = ImageTk.PhotoImage(bg)
    etiket = tk.Label(client, image=bg_tk)
    etiket.place(x=0, y=0, relwidth=1, relheight=1)


    mesaj_git = tk.Entry(client, font="Ariel", width=35)
    mesaj_git.place(x=10,y=450)

    gonder_but = tk.Button(client,text="Gönder" , command=lambda: mesaj_gonder(mesaj_git.get()))
    gonder_but.place(x=440, y=450)

    tüm_mesajlar = tk.Text(client, font="Ariel", width=38, height=17)
    tüm_mesajlar.place(x=12, y=10)
    tüm_mesajlar.config(state="disabled")

    scrollbar = tk.Scrollbar(client, command=tüm_mesajlar.yview)
    scrollbar.place(x=470, y=10, height=410)
    tüm_mesajlar.config(yscrollcommand=scrollbar.set)

    def mesaj_gonder(mesaj):
        if not mesaj.strip():
            return

        sifreli_mesaj = sifreleme.sifrele(mesaj, anahtar)

        veri = sozluk.bıc["nickname"] + ":" + sifreli_mesaj +"-"+ lobi_kod + "<" + "\n"

        try:
            sock.sendall(veri.encode("utf-8"))
            mesaj_git.config(state="normal")
            mesaj_git.delete(0, tk.END)
        except OSError:
            print("Mesaj gönderilemedi.")

    dosya = sock.makefile("r", encoding="utf-8")

    def mesaj_al():
        try:
            while True:
                gelen_mesaj = dosya.readline()

                
                
                if not gelen_mesaj:
                    print("gelen mesaj yok")
                    break

                parcalar = gelen_mesaj.split(":")
                nickname = parcalar[0]
                sifreli_mesaj = parcalar[1]
                cozulmus_mesaj = sifreleme.sifre_coz(sifreli_mesaj, anahtar)
                

                tüm_mesajlar.config(state="normal")
                tüm_mesajlar.insert(tk.END, nickname + ": " + cozulmus_mesaj + "\n")
                tüm_mesajlar.config(state="disabled")
        except ConnectionResetError:
            print("Bağlantı kesildi.")
        finally:
            print("kapatıyorum")
            dosya.close()
            sock.close()

    threading.Thread(target=mesaj_al, daemon=True).start()

    client.mainloop()

client_ekrani()








