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

def sifrele():
    metin = giris.get()
    cıktı.configure(state="normal")
    cıktı.delete(0, tk.END)
    cıktı.insert(0, metin)
    cıktı.configure(state="readonly")


def kopyala():
    yazi = cıktı.get()

    pencere.clipboard_clear()
    pencere.clipboard_append(yazi)
    pencere.update()

    
    

giris = tk.Entry(pencere, font=("Arial", 20), bg="grey")
giris.pack(pady=20)

cıktı = tk.Entry(pencere, font=("Arial", 20), bg="grey", state="readonly")
cıktı.pack(pady=50)

kopyala_buton = tk.Button(pencere, image=kopyala_icon, command=kopyala)
kopyala_buton.place(x=410, y=120)

sif_buton = tk.Button(pencere, text="Şifrele", font=("Arial", 20), bg="grey", command=sifrele)
sif_buton.pack(pady=30)


pencere.mainloop()