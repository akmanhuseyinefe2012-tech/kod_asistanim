import turtle

# Kullanıcıdan eksen sayısını alma ve dönüş açısını hesaplama
eksen_sayisi = int(input("Kaç eksenli bir geometrik fraktal çizmek istersiniz?: "))
aci = 360 / eksen_sayisi

# Çizim penceresi ve kaplumbağa ayarları (İsteğe bağlı hız ve arka plan)
turtle.speed(0)
turtle.bgcolor("black")
turtle.pencolor("cyan")

# Başlangıç çizgi uzunluğu sayacı
cizgi_boyu = 0

# Sonsuz döngü başlangıcı
while True:
    turtle.forward(cizgi_boyu)
    turtle.left(aci)
    
    # Güvenlik kontrolü ve sonsuz döngü kapanından çıkış
    if cizgi_boyu >= 300:
        print(f"Program Güvenliği Sağlandı: {cizgi_boyu} piksel sınırında sonsuz döngü kırıldı.")
        break
        
    # Spiral etki için çizgi boyunu artırma
    cizgi_boyu += 2

# Çizim tamamlandığında ekranın açık kalmasını sağlama
turtle.done()
