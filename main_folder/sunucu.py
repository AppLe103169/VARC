import socket

lobiler = {}
lobiler["lobi1"] = "lobi1"
lobiler["lobi2"] = "lobi2"

dağıtılacak_mesaj = {}
gönderilecek_bilgiler = {}

def test():
    print(gönderilecek_bilgiler["kullanıcı_adi"], ":" , dağıtılacak_mesaj["mesaj"])
#napıcağımızı bilmiyoruz ama şimdilik bu şekilde bıraktık saygılar alptuğradan