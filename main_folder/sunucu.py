import socket
import sozluk


def test():

    import socket


    

    ad = sozluk.bıc["nickname"]
    mesaj = sozluk.bıc["mesaj"]

    iletilecek = f"{ad}: {mesaj}"




    server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    server.bind(("0.0.0.0", 5000))
    server.listen()

    print("Sunucu çalışıyor...")

    while True:
        client, address = server.accept()

        print("Bağlanan:", address)

        client.sendall((iletilecek + "\n").encode("utf-8"))

        client.close() 