import socket
import threading

clients = []

lobiler = {
    "lobi1": [],
    "lobi2": [],
    "lobi3": []
}

istemci_lobileri = {}

lobi_lock = threading.Lock()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 5000))
server.listen()

print("Sunucu başlatıldı. Bağlantılar bekleniyor...")

def mesaj_yolla(gonderen, mesaj, lobi):
    veri = f"{gonderen}:{mesaj}"
    with lobi_lock:
        hedefler = list(lobiler[lobi])

    for client in hedefler:
        try:
            client.sendall((veri + "-" + "\n").encode("utf-8"))

        except OSError:
             print("mesaj gönderilemedi")
             with lobi_lock:
                if client in lobiler[lobi]:
                    lobiler[lobi].remove(client)
                    client.close()

def client_handler(client, address):
    print("bağlandı: ", address)

    try:
        dosya = client.makefile("r", encoding="utf-8")

        while True:
            mesaj = dosya.readline()
            parcalar = mesaj.split(":")
            ad = parcalar[0]
            sfmsj = parcalar[1]
            lobi_p = sfmsj.split("-")
            lobi = lobi_p[1]
            ama = lobi.split("<")

            if ama[0] not in lobiler:
                client.sendall("Geçersiz lobi adı".encode("utf-8"))
                client.close()
                return
            with lobi_lock:
                if client not in lobiler[ama[0]]:
                    lobiler[ama[0]].append(client)
                istemci_lobileri[client] = ama[0]

            if not mesaj:
                print("mesaj yok")
                break
            mesaj_yolla(ad, lobi_p[0], ama[0])

    except(ConnectionResetError, OSError):
            print("bağlantı kesildi: ", address)
    finally:
        client.close()
        print("bağlantı kapatıldı: ", address)

try:
    while True:
        client, address = server.accept()
        clients.append(client)
        threading.Thread(target=client_handler, args=(client, address), daemon=True).start()
except KeyboardInterrupt:
    print("Sunucu kapatılıyor...")
finally:
    server.close()
    print("Sunucu kapatıldı.")