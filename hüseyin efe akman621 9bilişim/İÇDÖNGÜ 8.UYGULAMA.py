import turtle

# Ekran ve kalem ayarları
ekran = turtle.Screen()
ekran.bgcolor("white")
ekran.title("Kod Asistan - Fraktal Geometri (v0.3)")

asistan_kalem = turtle.Turtle()
asistan_kalem.speed(0)  # En hızlı çizim modu
asistan_kalem.pensize(2)

# DIŞ DÖNGÜ: 36 farklı açıda şekil çizimi için döner
for dis_sira in range(36):

    # c) Deney: Her turda sıraya göre renk değişimi (Çift: Mor, Tek: Mavi)
    if dis_sira % 2 == 0:
        asistan_kalem.pencolor("purple")
    else:
        asistan_kalem.pencolor("blue")

    # İÇ DÖNGÜ: Tek bir geometrik şeklin (üçgenin) kenarlarını çizer
    for ic_sira in range(3):
        asistan_kalem.forward(120)
        asistan_kalem.left(120)

    # İÇ DÖNGÜNÜN BİTİŞ ALANI
    # Bir sonraki üçgenin üst üste binmemesi için ekseni 10 derece kaydırıyoruz.
    asistan_kalem.right(10)

print(
    "Algoritma Tamamlandı: 36 adet üçgen, iç içe döngü mimarisiyle işlendi."
)
turtle.done()
