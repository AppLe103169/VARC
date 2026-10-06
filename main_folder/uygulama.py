import tkinter as tk
from tkinter import messagebox
import sunucu
import sifreleme



client = tk.Tk()
client.title("client")
client.geometry("500x500")

port_num = tk.Entry(client, font="Ariel", width=20)
port_num.place(x=50 , y=20)

baglan_but = tk.Button(client, text="bağlan" , command=sunucu.baglan)
baglan_but.place(x=50 , y=50)

mesaj_git = tk.Entry(client, font="Ariel", width=40)
mesaj_git.place(x=10,y=450)

gonder_but = tk.Button(client, text="gönder" , command=sunucu.gonder)
gonder_but.place(x=400, y=450)

anahtar_kelime = tk.Entry(client, font="Ariel", width=20)
anahtar_kelime.place(x= 260, y=20)


client.mainloop()