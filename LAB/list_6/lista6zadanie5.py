# Szymon Jaworski, zadanie nr 5 z listy 6
lst = [1,2,3]

try: #próba przypisania wartości listy na indeksie 4, a lista mieści 3 wartości
    lst[3] = 3
except IndexError as err: #Przechwyt IndexError jako zmienna err, wypisanie niestandardowej wiadomości
    print(f"Błąd, przyczyna: {err}")