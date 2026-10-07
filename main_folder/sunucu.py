def baglan():
    from uygulama import port_num
    from tkinter import messagebox

    port = port_num.get()
    print(port)

    if 1000 <= int(port) <=9999:
        messagebox.showinfo("bağlandı","başarıyla bağlandı")

def gonder():
    from uygulama import mesaj_git
    from sifreleme import sifrele
    arsiv = sifrele(mesaj_git.get())  
    print(arsiv)

