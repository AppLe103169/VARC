import tkinter as tk
from pathlib import Path
import PIL
from PIL import Image, ImageTk

pencere = tk.Tk()
pencere.title("sifreleme")
pencere.geometry("500x500")
pencere.configure(bg="grey")
pencere.resizable(False, False)

# Load the image relative to this script
base_dir = Path(__file__).resolve().parent
image1 = Image.open(base_dir / "copy-solid.png")
image1 = image1.resize((40, 40), Image.LANCZOS)
kopyala_icon = ImageTk.PhotoImage(image1)

image2 = Image.open(base_dir / "lock-solid.png")
image2 = image2.resize((40, 40), Image.LANCZOS)
kilit_icon = ImageTk.PhotoImage(image2)

image3 = Image.open(base_dir / "lock-open-solid.png")
image3 = image3.resize((40, 40), Image.LANCZOS)
coz_icon = ImageTk.PhotoImage(image3)

def sifrele():
    metin = giris.get()
    anahtar_deg = anahtar.get()
    deger = 0
    for alp in anahtar_deg:
        print(alp , end="--->")
        deger = ord(alp) + int(deger)
        print(deger)

    sifrelenmis_metin = ""
    for harf in metin:
        new_harf = ord(harf) + int(deger)
        new_metin = chr(new_harf)
        sifrelenmis_metin += new_metin

    print(sifrelenmis_metin, end="")
    cıktı.configure(state="normal")
    cıktı.delete(0, tk.END)
    cıktı.insert(0, sifrelenmis_metin)
    cıktı.configure(state="readonly")
            


def kopyala():
    yazi = cıktı.get()

    pencere.clipboard_clear()
    pencere.clipboard_append(yazi)
    pencere.update()

def sifre_coz():
    metin = giris.get()
    anahtar_deg = anahtar.get()
    deger = 0
    for alp in anahtar_deg:
        print(alp , end="--->")
        deger = ord(alp) + int(deger)
        print(deger)

    cozulmus_metin = ""
    for harf in metin:
        new_harf = ord(harf) - int(deger)
        new_metin = chr(new_harf)
        cozulmus_metin += new_metin

    print(cozulmus_metin, end="")
    cıktı.configure(state="normal")
    cıktı.delete(0, tk.END)
    cıktı.insert(0, cozulmus_metin)
    cıktı.configure(state="readonly")

    
    

giris = tk.Entry(pencere, font=("Arial", 20), bg="grey")
giris.place(x=100, y=50)

cıktı = tk.Entry(pencere, font=("Arial", 20), bg="grey", state="readonly")
cıktı.place(x=100, y=120)

kopyala_buton = tk.Button(pencere, image=kopyala_icon, command=kopyala)
kopyala_buton.place(x=410, y=120)


coz_buton = tk.Button(pencere, image=coz_icon, command=sifre_coz)
coz_buton.place(x=250, y=200)

sif_buton = tk.Button(pencere, image=kilit_icon, command=sifrele)
sif_buton.place(x=200, y=200)

anahtar = tk.Entry(pencere, font=("Arial", 20))
anahtar.place(x=100, y=300)

#deneme yazısı blah
pencere.mainloop()