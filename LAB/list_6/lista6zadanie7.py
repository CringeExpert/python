# Szymon Jaworski, zadanie nr 6 z listy 6

import string

def compress(text):

    if not(text.isalpha()): #jeśli nie składa się tylko liter to zwróć none
        return None

    else:
        result = "" #zmienna do której będziemy dodawać policzone znaki
        counter = 1 #zmienna licząca ilość powtórzonych liter

        for i in range(len(text) - 1): #iterujemy długości stringa - 1 aby nie wyjść poza indeks

            if text[i] == text[i+1]: #jeśli następna litera jest taka sama jak poprzednia to licznik wzrasta o 1
                counter += 1

            else: #po policzeniu dodajemy do wyniku analizowaną literę razem z liczbą wystąpień
                result += text[i] + str(counter if counter > 1 else "") #jeśli liczba jest większa od jeden, w przeciwnym wypadku dodajemy "" (nic)

                counter = 1 #reset licznika po dodaniu

        result += text[i] + str(counter if counter > 1 else "") #obsłużenie ostatniej litery która nie była brana pod uwagę w pętli

        return result



def decompress(text):
    result = ""

    if not(text.isalnum()): #Jeśli nie posiada w sobie tylko liter lub/oraz cyfr zwróć None
        return None

    i = 0
    while i < len(text) - 1:

        if text[i].isalpha():

            num = ""
            j = 1
            while text[i+j].isdigit() and i+j < len(text) - 1:
                num += text[i+j]
                j += 1

                result += text[i] * int(num) if num else ""
            

        
    
        i += 1

    
           

        

    return result




    
print(compress("ABBCCCDDDD"))

print("ABBCCCDDDD")
print(decompress("AB2C3D4"))


   



            
            

            