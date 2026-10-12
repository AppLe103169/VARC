def baglan():
    from uygulama import port_num
    from tkinter import messagebox

    port = port_num.get()
    print(port)
    messagebox.showinfo("bağlandı", "başarıyla bağlandı")

def gonder():
    from uygulama import mesaj_git
    print(mesaj_git.get())

def arsiv(mesaj, anahtar):
    import sifreleme
    from tkinter import messagebox
    sifrelenmis_metin = sifreleme.sifrele(mesaj, anahtar)
    messagebox.showinfo("şifrelenmiş metin",sifrelenmis_metin)