import turtle
import time

# Uygulama Verileri ve Liste Tanımlamaları
gecmis_talepler = []
onayli_komutlar = ["hesapla", "listele", "ciz", "cikis"]

print("==========================================")
print("   KOD-ASİSTAN v1.0 (İLK KARARLI SÜRÜM)   ")
print("==========================================")
print("Kullanılabilir Komutlar:", onayli_komutlar)

# Ana Uygulama Döngüsü (while motoru ve hata avcılığı)
while True:
    # Kullanıcıdan girdi alma ve standartlaştırma
    talep = input("\nLütfen bir komut giriniz: ").strip().lower()
    
    # Liste metodu: Girilen her talebi geçmiş listesine ekleme
    gecmis_talepler.append(talep)

    # Koşul Yapısı: Kullanıcı taleplerini süzebilen dinamik karar blokları
    if talep == "cikis":
        print("Kod-Asistan kapatılıyor. İyi çalışmalar!")
        break  # Döngüyü güvenli şekilde sonlandırır

    elif talep == "hesapla":
        # Hata avcılığı (try-except) ile güvenli sayı girişi
        try:
            adet = int(input("Kaç adet sayının ortalamasını almak istersiniz?: "))
            sayilar = []
            
            # for döngüsü ile kullanıcıdan liste elemanlarını toplama
            for i in range(adet):
                sayi = float(input(f"{i+1}. sayıyı giriniz: "))
                sayilar.append(sayi)  # Liste metodu: append()
            
            if len(sayilar) > 0:
                sayilar.sort()  # Liste metodu: sort() ile küçükten büyüğe sıralama
                ortalama = sum(sayilar) / len(sayilar)
                print(f"Sıralı Liste: {sayilar}")
                print(f"Sayıların Ortalaması: {ortalama:.2f}")
            else:
                print("Hata: Hesaplanacak sayı girilmedi.")
                
        except ValueError:
            print("Hata Avcısı: Lütfen yalnızca sayısal değerler giriniz!")

    elif talep == "listele":
        print("\n--- Oturum Boyunca Girilen Tüm Talepler ---")
        if len(gecmis_talepler) == 0:
            print("Henüz bir işlem yapılmadı.")
        else:
            # for döngüsü ile liste elemanlarını numaralandırarak yazdırma
            for sira, kayit in enumerate(gecmis_talepler, start=1):
                print(f"{sira}. İşlem -> {kayit}")
            
            # Liste metodu: count() ile belirli bir komutun kullanım sayısını bulma
            cizim_sayisi = gecmis_talepler.count("ciz")
            print(f"Toplam çizim komutu kullanılma sayısı: {cizim_sayisi}")

    elif talep == "ciz":
        print("Turtle grafik katmanı başlatılıyor... Lütfen açılan pencereyi kontrol edin.")
        
        # Turtle Görselleştirme Modülü
        ekran = turtle.Screen()
        ekran.title("Kod-Asistan v1.0 - Grafik Katmanı")
        ekran.bgcolor("black")
        
        kalem = turtle.Turtle()
        kalem.speed(0)  # En yüksek çizim hızı
        renkler = ["cyan", "magenta", "yellow", "lime"]
        
        # İç içe döngüler (Nested Loops) ile geometrik desen oluşturma
        for dis_tur in range(12):  # 12 farklı açıda kare çizer
            kalem.color(renkler[dis_tur % len(renkler)])
            for ic_kenar in range(4):  # Tek bir karenin 4 kenarını çizer
                kalem.forward(100)
                kalem.right(90)
            kalem.right(30)  # Her kareden sonra 30 derece döner
            
        print("Çizim tamamlandı! Ana menüye dönmek için grafik penceresine tıklayın.")
        ekran.exitonclick()
        # Yeni çizimler için turtle ortamını sıfırlama
        turtle.TurtleScreen._RUNNING = True

    else:
        # Geçersiz komut uyarısı ve listeden hatalı son kaydı silme seçeneği
        print(f"Uyarı: '{talep}' geçerli bir komut değil!")
        print(f"Lütfen şu komutlardan birini deneyin: {onayli_komutlar}")
