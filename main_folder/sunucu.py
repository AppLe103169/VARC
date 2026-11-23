import socket
import sozluk
def sunucuyu_baslat(mesaj, nickname):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 5000))
    server.listen()

    print("Bağlantı bekleniyor...")

    client, address = server.accept()
    print("Bağlandı:", address)

    

    while True:
        client.sendall((nickname + ":" + mesaj + "\n").encode("utf-8"))


    client.close()
    server.close()

    