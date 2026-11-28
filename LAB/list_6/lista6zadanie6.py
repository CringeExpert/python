# Szymon Jaworski, zadanie nr 6 z listy 6

lst = [1,2,3]

try: #próba wywołania atrybutu upper() na liście - listy go nie posiadają 
    lst.upper()
except AttributeError as err: #Przechwyt AttributeError jako zmienna err, wypisanie niestandardowej wiadomości
    print(f"Błąd, przyczyna: {err}")