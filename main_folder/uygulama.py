#global kütüphaneler
import socket
import tkinter as tk
import sozluk
import threading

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
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    import sifreleme
    
        
    sock.connect(("10.185.182.117", 5000))
    
    lobi_kod = bilgi["lobi_kod"]
    anahtar_kelime = bilgi["anahtar_kelime"]
    anahtar = sifreleme.anahtar_olustur(anahtar_kelime)
    
    client = tk.Tk()
    client.title(lobi_kod)
    client.geometry("500x500")

    mesaj_git = tk.Entry(client, font="Ariel", width=37)
    mesaj_git.place(x=10,y=450)

    gonder_but = tk.Button(client,text="gönder" , command=lambda: mesaj_gonder(mesaj_git.get()))
    gonder_but.place(x=410, y=450)

    tüm_mesajlar = tk.Text(client, font="Ariel", width=52, height=10)
    tüm_mesajlar.place(x=12, y=10)
    tüm_mesajlar.config(state="disabled")

    def mesaj_gonder(mesaj):
        if not mesaj.strip():
            return

        sifreli_mesaj = sifreleme.sifrele(mesaj, anahtar)

        veri = sozluk.bıc["nickname"] + ":" + sifreli_mesaj + "\n"

        try:
            sock.sendall(veri.encode("utf-8"))
            mesaj_git.config(state="normal")
            mesaj_git.insert(tk.END, sozluk.bıc["nickname"] + ": " + mesaj)
            mesaj_git.delete(0, tk.END)
        except OSError:
            print("Mesaj gönderilemedi.")

    dosya = sock.makefile("r", encoding="utf-8")

    def mesaj_al():
        try:
            while True:
                gelen_mesaj = dosya.readline()

                if not gelen_mesaj:
                    break

                nickname, sifreli_mesaj = gelen_mesaj.strip().split(":", 1)
                cozulmus_mesaj = sifreleme.sifre_coz(sifreli_mesaj, anahtar)

                tüm_mesajlar.config(state="normal")
                tüm_mesajlar.insert(tk.END, nickname + ": " + cozulmus_mesaj + "\n")
                tüm_mesajlar.config(state="disabled")
        except ConnectionResetError:
            print("Bağlantı kesildi.")
        finally:
            dosya.close()
            sock.close()

    def mesajdin():
        while True:
            mesaj = sock.recv(1024).decode("utf-8")
            print("Gelen mesaj:", mesaj.strip())

    threading.Thread(target=mesaj_al, daemon=True).start()

    client.mainloop()

client_ekrani()








