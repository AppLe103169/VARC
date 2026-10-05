import tkinter as tk

client = tk.Tk()
client.title("client")
client.geometry("500x500")

port_num = tk.Entry(client, font="Ariel", width=40)
port_num.pack(pady = 20)

port = port_num.get
client.mainloop()