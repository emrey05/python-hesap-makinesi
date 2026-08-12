# Proje: Hesap makinesi
# Amaç: Kullanıcının sayılarla çok basit hesaplamalar yapmasını sağlamak
# Geliştirici: Emre Yabanoğlu


def topla():
    return sayi1 + sayi2
def cikar():
    return sayi1 - sayi2
def carp():
    return sayi1 * sayi2
def bolme():
    return sayi1 / sayi2
sayi1= int(input("İlk sayıyı giriniz: "))
sayi2= int(input("İkinci sayıyı giriniz: "))
while True:
    islem=input("Yapmak istediğiniz işlemi sembolüyle giriniz: ")
    if islem == "+":
        print("İşlem sonucu: "+str(topla()))
        break
    elif islem == "-":
        print("İşlem sonucu: "+str(cikar()))
        break
    elif islem == "*":
        print("İşlem sonucu: "+str(carp()))
        break
    elif islem =="/":
        print("İşlem sonucu: "+str(bolme()))
        break
    else:
        print("Lütfen geçerli işlem giriniz!")

