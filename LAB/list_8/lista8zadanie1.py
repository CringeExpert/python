# Szymon Jaworski, zadanie nr 1 z listy 8

from trojkat import obwod, pole, rodzaj_trojkata_boki,rodzaj_trojkata_katy,trojkat_czy_istnieje

#zabezpieczenie przed tym, czy dany trójkąt istnieje jest uwzględnione również w funkcjach modułu trojkat.py

a, b, c = map(float, input("Podaj boki (oddzielone przecinkiem): ").split(",")) 

if not trojkat_czy_istnieje(a,b,c):
    print("Taki trójkąt nie istnieje!")

print(f"Obwód trójkąta to: {obwod(a,b,c)}")
print(f"Pole trójkąta to: {pole(a,b,c)}")
print(f"Rodzaj trójkąta ze względu na boki to: {rodzaj_trojkata_boki(a,b,c)}")
print(f"Rodzaj trójkąta ze względu na kąty to: {rodzaj_trojkata_katy(a,b,c)}")