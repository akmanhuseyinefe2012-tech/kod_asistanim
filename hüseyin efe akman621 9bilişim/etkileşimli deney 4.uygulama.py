import random

# 1 ile 50 arasında rastgele bir gizli sayı belirlenir
gizli_sayi = random.randint(1, 50)
kalan_hak = 5

print("--- Sayı Tahmin Oyununa Hoş Geldiniz (v0.2) ---")
print("1 ile 50 arasında bir sayı tuttum. Toplam 5 hakkınız var.")

# Deney (b) şıkkını test etmek isterseniz aşağıdaki satırın başındaki '#' işaretini kaldırabilirsiniz:
# print(f"[TEST İPUCU] Gizli Sayı: {gizli_sayi}")

while kalan_hak > 0:
    print(f"\nKalan Hakkınız: {kalan_hak}")
    
    try:
        tahmin = int(input("Tahmininizi giriniz (1-50): "))
    except ValueError:
        print("Uyarı: Lütfen sadece tam sayı giriniz!")
        continue

    # 2. Aşama - (a) Deneyi: Aralık dışı giriş kontrolü (continue işlevi)
    if tahmin < 1 or tahmin > 50:
        print("Uyarı: Lütfen 1 ile 50 arasında geçerli bir sayı giriniz!")
        continue  # Döngünün geri kalanını atlar ve başa döner; kalan_hak azalmaz.

    # Tahmin kontrolü ve yönlendirme
    if tahmin == gizli_sayi:
        print(f"Tebrikler! Gizli sayıyı ({gizli_sayi}) doğru tahmin ettiniz!")
        break  # 2. Aşama - (b) Deneyi: Doğru tahminde döngüyü anında sonlandırır.
    elif tahmin < gizli_sayi:
        print("İpucu: Daha YÜKSEK bir sayı giriniz.")
    else:
        print("İpucu: Daha DÜŞÜK bir sayı giriniz.")

    # Geçerli ama yanlış tahminlerde hak 1 azaltılır
    kalan_hak -= 1

# Döngü bittikten sonra çalışan blok
if kalan_hak == 0:
    print(f"\nOyun Bitti! Tahmin hakkınız kalmadı. Gizli sayı {gizli_sayi} idi.")

print("Program sonlandırıldı.")
