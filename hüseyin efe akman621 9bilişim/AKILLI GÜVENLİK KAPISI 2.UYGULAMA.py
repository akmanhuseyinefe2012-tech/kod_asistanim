# Akıllı Güvenlik Kapısı ve Veri Standardizasyonu Modülü

# b) Kullanıcıdan dinamik veri alma ve tip dönüşümü
rol_ham = input("Lütfen rolünüzü giriniz (yonetici / personel): ")
guvenlik_derecesi = int(input("Lütfen güvenlik derecenizi giriniz (1-5): "))

# c) Veri temizleme ve standart küçük harfe dönüştürme
# Türkçe karakter (İ -> i, I -> ı) sorunlarını önlemek için replace kullanıldı
rol = rol_ham.replace("İ", "i").replace("I", "ı").lower().strip()

# ç) İç içe koşullar ve if-elif-else merdiveni
if rol == "yonetici":
    print("Erişim izni verildi. Hoş Geldiniz Sayın Yönetici.")

elif rol == "personel":
    if guvenlik_derecesi >= 3:
        print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else:
        print("Erişim engellendi. Yetersiz güvenlik derecesi!")

else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")
