import random

sayi = random.randint(1, 100)
hak = 7

print("1 ile 100 arasında bir sayı tuttum.")
print("7 tahmin hakkın var.")

while hak > 0:
    tahmin = int(input("Tahminin: "))

    if tahmin == sayi:
        print("Bildin! Sayı", sayi, "idi.")
        break
    elif tahmin < sayi:
        print("Daha büyük bir sayı dene.")
    else:
        print("Daha küçük bir sayı dene.")

    hak = hak - 1

if hak == 0:
    print("Hakkın bitti. Sayı", sayi, "idi.")
