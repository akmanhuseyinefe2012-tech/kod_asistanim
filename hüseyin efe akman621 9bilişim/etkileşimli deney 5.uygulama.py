# Dosya Adı: kod_asistan_sepet_guncel.py
# Sürüm: v0.3 - Dinamik Sepet Mimarisi ve Veri Doğrulama Katmanı

sepet = []  # Geçerli ürün fiyatlarının tutulacağı dinamik liste

print("=== KOD-ASİSTAN SEPET HESAPLAYICI (v0.3) ===")
print("Ürün fiyatlarını giriniz (Hesaplamak için 'hesapla' yazınız):\n")

# 1. Döngü Türü: Kullanıcı 'hesapla' yazana kadar çalışan dinamik giriş döngüsü
while True:
    giris = input("Ürün fiyatı: ").strip()

    # b) Komut Kararlılığı: Büyük/küçük harf duyarsız kontrol (.lower() metodu)
    if giris.lower() == "hesapla":
        break  # Döngüyü güvenli bir şekilde sonlandırır

    # Sayısal değer dönüşümü ve kontrolü
    try:
        fiyat = float(giris)
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı veya 'hesapla' komutunu giriniz!")
        continue  # Hatalı metin girişini atlar, döngünün başına döner

    # a) Hata Atlama Testi: Negatif ve sıfır değerlerin listeye eklenmesini engelleme
    if fiyat <= 0:
        print(f"Uyarı: Geçersiz tutar ({fiyat} TL)! Fiyat 0'dan büyük olmalıdır.")
        continue  # Negatif/sıfır değeri atlar, sepet listesinin yapısını korur

    # Geçerli fiyat dinamik listeye eklenir
    sepet.append(fiyat)
    print(f"✓ {fiyat:.2f} TL sepete eklendi.")

# --- FATURA DETAY RAPORU ---
print("\n" + "=" * 35)
print("       FATURA DETAY RAPORU")
print("=" * 35)

if len(sepet) == 0:
    print("Sepetinizde hiç ürün bulunmamaktadır.")
else:
    toplam_tutar = 0.0
    # c) Kullanıcı Deneyimi: Bilgisayar indeksleri 0'dan başlarken,
    # insan okunabilirliği için sayaç 1'den başlatılır.
    urun_sayaci = 1

    # 2. Döngü Türü: Listedeki elemanları sırayla işleyen döngü
    for fiyat in sepet:
        print(f"{urun_sayaci}. Ürün Fiyatı : {fiyat:.2f} TL")
        toplam_tutar += fiyat
        urun_sayaci += 1

    print("-" * 35)
    print(f"Toplam Ürün Adedi : {len(sepet)}")
    print(f"GENEL TOPLAM      : {toplam_tutar:.2f} TL")
print("=" * 35)
