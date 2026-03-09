def print_pascal_stars(n):
    for i in range(n):
        # Hizalama için boşluk bırakır
        print(" " * (n - i), end="")
        
        # Pascal üçgeni katsayı mantığı
        val = 1
        for j in range(i + 1):
            # Sayı yerine yıldız basıyoruz
            print("* ", end="")
            val = val * (i - j) // (j + 1)
        print()

# Kullanıcıdan satır sayısını al
try:
    rows = int(input("Satır sayısını giriniz: "))
    print_pascal_stars(rows)
except ValueError:
    print("Lütfen geçerli bir sayı giriniz.")