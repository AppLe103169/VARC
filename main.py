import tkinter as tk

def sifrele():
    metin = giris.get()
    cıktı.configure(state="normal")
    cıktı.delete(0, tk.END)
    cıktı.insert(0, metin)
    cıktı.configure(state="readonly")
    
    


pencere = tk.Tk()
pencere.title("sifreleme")
pencere.geometry("500x500")
pencere.configure(bg="grey")

giris = tk.Entry(pencere, font=("Arial", 20), bg="grey")
giris.pack(pady=20)

cıktı = tk.Entry(pencere, font=("Arial", 20), bg="grey", state="readonly")
cıktı.pack(pady=50)

sif_buton = tk.Button(pencere, text="Şifrele", font=("Arial", 20), bg="grey", command=sifrele)
sif_buton.pack(pady=30)


pencere.mainloop()