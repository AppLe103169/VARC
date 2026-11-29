
import socket

def sunucuyu_baslat():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 5000))
    server.listen()

    print("Bağlantı bekleniyor...")

    client, address = server.accept()
    print("Bağlandı:", address)

    dosya = client.makefile("r", encoding="utf-8")

    try:
        while True:
            mesaj = dosya.readline()

            if not mesaj:
                break

            print("Gelen mesaj:", mesaj.strip())

    except ConnectionResetError:
        print("Bağlantı kesildi.")

    finally:
        dosya.close()
        client.close()
        server.close()


sunucuyu_baslat()
