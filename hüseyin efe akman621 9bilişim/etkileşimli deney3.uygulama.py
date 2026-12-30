while True:
    print("\n--- ANA MENÜ ---")
    print("1. Sepet Tutarı Hesapla")
    print("2. Kargo Ücreti Sorgula")
    print("3. Çıkış")

    secim = input("Lütfen yapmak istediğiniz işlemi seçiniz (1/2/3): ")

    # Hatalı girişleri en başta filtreleyen yapı (3. Aşama İyileştirmesi)
    if secim != "1" and secim != "2" and secim != "3":
        print("\nHatalı Seçim! Girdiğiniz değer menü standartlarına uymuyor.")
        print("Lütfen yalnızca 1, 2 veya 3 değerlerinden birini giriniz.")
        continue

    if secim == "1":
        print("\n--- SEPET HESAPLAMA ---")
        urun_fiyati = float(input("Ürün fiyatını giriniz (TL): "))
        adet = int(input("Ürün adedini giriniz: "))
        toplam = urun_fiyati * adet
        print(f"Toplam Sepet Tutarınız: {toplam:.2f} TL")

    elif secim == "2":
        print("\n--- KARGO SORGULAMA ---")
        sepet_tutari = float(input("Sepet tutarınızı giriniz (TL): "))
        if sepet_tutari >= 500:
            print("Tebrikler! Kargonuz ÜCRETSİZ.")
        else:
            print("Kargo ücreti: 49.90 TL")

    elif secim == "3":
        print("\nÇıkış işlemi başlatılıyor...")
        break

print("\n=== PROGRAM BAŞARIYLA KAPATILDI ===")

