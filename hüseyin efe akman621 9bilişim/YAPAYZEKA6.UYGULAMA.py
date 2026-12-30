sepet_listesi = [100.0, 250.0, 75.0]
print("--- Yapay Zekâ Sepet Yönetim Sistemi ---")

while True:
    girdi = input("Ürün fiyatı giriniz veya çıkmak için 'ÇIKIŞ' yazınız: ")
    
    # Türkçe 'i' ve 'ı' harflerinin büyük/küçük harf dönüşüm sorununu önlemek için düzeltme
    temiz_girdi = girdi.strip().replace("i", "İ").replace("ı", "I").upper()
    if temiz_girdi == "ÇIKIŞ":
        print("Hesaplama yapılıyor...")
        break
        
    # Geçersiz metin girişlerinde programın çökmesini engelleme
    try:
        # Virgülle girilen ondalıklı sayıları (örn: 12,50) noktaya çevirerek kabul etme
        fiyat = float(girdi.replace(",", "."))
        if fiyat < 0:
            print("Hata: Ürün fiyatı negatif olamaz!")
            continue
        sepet_listesi.append(fiyat)
        print(f"Ürün eklendi. Sepetteki Ürün Sayısı: {len(sepet_listesi)}")
    except ValueError:
        print("Hata: Lütfen geçerli bir sayısal fiyat veya 'ÇIKIŞ' yazınız.")

sayac = 0

while sayac < 3:
    sayac += 1
    print(f"Doğrulanıyor... İşlem Sırası: {sayac}")

# Liste boş değilse son elemana güvenli erişim (-1 indeksi)
if sepet_listesi:
    print(f"En son eklenen ürünün fiyatı: {sepet_listesi[-1]} TL")
    print(f"Sepet Toplamı: {sum(sepet_listesi)} TL")
else:
    print("Sepetinizde hiç ürün bulunmuyor.")
