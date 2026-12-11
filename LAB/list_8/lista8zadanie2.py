# Szymon Jaworski, zadanie nr 2 z listy 8

import SzyfrCezara

tekst = input("Podaj tekst: ")
przesuniecie = int(input("Podaj przesuniecie: "))

print(f"Zaszyfrowana wiadomość: {SzyfrCezara.szyfruj(tekst,przesuniecie)}")