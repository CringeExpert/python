# Szymon Jaworski, zadanie nr 6 z listy 6

def compress(string):

    if not(string.isalpha()): #jeśli nie składa się tylko liter to zwróć none
        return None

    else:
        result = "" #zmienna do której będziemy dodawać policzone znaki
        counter = 1 #zmienna licząca ilość powtórzonych liter

        for i in range(len(string) - 1): #iterujemy długości stringa - 1 aby nie wyjść poza indeks

            if string[i] == string[i+1]: #jeśli następna litera jest taka sama jak poprzednia to licznik wzrasta o 1
                counter += 1

            else: #po policzeniu dodajemy do wyniku analizowaną literę razem z liczbą wystąpień
                result += string[i] + str(counter if counter > 1 else "") #jeśli liczba jest większa od jeden, w przeciwnym wypadku dodajemy "" (nic)

                counter = 1 #reset licznika po dodaniu

        result += string[i] + str(counter if counter > 1 else "") #obsłużenie ostatniej litery która nie była brana pod uwagę w pętli

        return result

print(compress("AAABBBBCAAAaaDD"))

def decompress(string):
    result = ""



            
            

            