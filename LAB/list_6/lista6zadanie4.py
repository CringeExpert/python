# Szymon Jaworski, zadanie nr 4 z listy 6

x = input("Podaj liczbę całkowitą:")

try: #Próbojemy zmienić string na napis, jeśli jest to liczba rzeczywista, program nie zgłosi błędu
    float(x) 
except:
    raise TypeError("Dane nie są liczbą!")

try: #Sprawdzamy czy podany napis można zamienić na l. całk., int("2") nie zgłosi błędu, ale int("2.2") już tak
    int(x)
except:
    raise ValueError("Nie podano liczby całkowitej!")

#2 nie zwróci błędu
#2.2 zwróci ValueError
#abc zwróci TypeError

