import turtle

# Ekran ve kalem ayarları
ekran = turtle.Screen()
ekran.bgcolor("black")
ekran.title("Kod-Asistan v0.3 - Geometrik Çini Deseni")

kalem = turtle.Turtle()
kalem.speed(0)  # En hızlı çizim modu
kalem.pensize(2)

renkler = ["#00FFFF", "#FF00FF", "#FFFF00", "#00FF00", "#FF6600", "#FFFFFF"]

# Dış döngü: Temel motifi 36 kez 10'ar derece döndürerek çoğaltır (36 * 10 = 360 derece)
for i in range(36):
    kalem.color(renkler[i % len(renkler)])  # Her turda farklı renk seçer
    
    # İç döngü: Tek bir temel geometrik şekil (kare) çizer
    for j in range(4):
        kalem.forward(120)
        kalem.right(90)
        
    # Dış döngü adımı: Bir sonraki kare için açıyı 10 derece kaydırır
    kalem.right(10)

kalem.hideturtle()
ekran.mainloop()
