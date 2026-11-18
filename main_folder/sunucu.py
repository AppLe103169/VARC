from http import server
import socket
import sozluk

mesaj = ""
ad = sozluk.bıc["nickname"]
def sunucu():
    
    
    server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    server.bind(("0.0.0.0", 5000))
    server.listen()

    print("Sunucu çalışıyor...")

def gönder():
        while True:
            client, address = server.accept()
            
            print("Bağlanan:", address)
    
            client.sendall((ad + ":" + mesaj + "\n").encode("utf-8"))
    
        
            client.close()

    