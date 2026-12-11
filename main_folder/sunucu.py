
import socket
import threading

clients = []

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("0.0.0.0", 5000))
server.listen()

print("bağlantı bekleniyor...")

def mesaj_yolla(gonderen, mesaj):
    for client in clients:
        if client != gonderen:
            try:
                client.sendall(mesaj.encode("utf-8"))
            except:
                print("Mesaj gönderilemedi.")
                clients.remove(client)
                client.close()

def client_handler(client_socket, addr):
    print(f"{addr} bağlandı.")

    try:
        dosya = client_socket.makefile("r", encoding="utf-8")

        while True:
            mesaj = dosya.readline()
            if not mesaj:
                break
            print("gelen mesaj:", mesaj.strip())
            mesaj_yolla(client_socket, mesaj)

    except (ConnectionResetError, OSError):
        print(f"{addr} bağlantısı kesildi.")
    finally:
        if client_socket in clients:
            clients.remove(client_socket)
        client_socket.close()
        print(f"{addr} bağlantısı kapatıldı.")

try:
    while True:
        client, addr = server.accept()
        clients.append(client)
        thread = threading.Thread(target=client_handler, args=(client, addr))
        thread.start()
except KeyboardInterrupt:
    print("Sunucu kapatılıyor...")
finally:
    print("Tüm bağlantılar kapatılıyor...")
    server.close()