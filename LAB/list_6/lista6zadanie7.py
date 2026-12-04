# Szymon Jaworski, zadanie nr 7 z listy 6

import unittest
import random
import string

def compress(text):

    if not(text.isalpha()): #jesli nie sklada sie tylko liter to zwroc none
        return None

    result = "" #zmienna do ktorej bedziemy dodawac policzone znaki
    counter = 1 #zmienna liczaca ilosc powtorzonych liter

    for i in range(len(text) - 1): #iterujemy dlugosci stringa - 1 aby nie wyjsc poza indeks

        if text[i] == text[i+1]: #jesli nastepna litera jest taka sama jak poprzednia to licznik wzrasta o 1
            counter += 1

        else: #po policzeniu dodajemy do wyniku analizowana litere razem z liczba wystapien
            result += text[i] + str(counter if counter > 1 else "") #jesli liczba jest wieksza od jeden, w przeciwnym wypadku dodajemy "" (nic)

            counter = 1 #reset licznika po dodaniu

    result += text[-1] + (str(counter) if counter > 1 else "") #obsluzenie ostatniej litery ktora nie byla brana pod uwage w petli

    return result

def decompress(text):
    result = "" #zmienna na wynik

    if not(text.isalnum()): #Jesli nie posiada w sobie tylko liter lub/oraz cyfr zwroc None
        raise ValueError("Podano złą wartość")

    i = 0

    if not text[i].isalpha(): #Jesli pierwsza litera to nie litera, to dane wejściowe mają zły format
        raise ValueError("Tekst ma zły format")
    
    while i < len(text): #petla iterujaca po napisie wejsciowym

        num = ""
        j = 1

        while i+j < len(text) and text[i+j].isdigit(): #jesli nastepna litera nie wykracza poza indeks oraz jest cyfrą to zapisuje kolejne cyfry
            num += text[i+j]
            j += 1

        result += text[i] * int(num) if num else text[i] #jesli num ma w sobie cyfre to zapisz do wyniku tyle liter, jesli nie - zapisz tylko litere

        i += len(num)+1 #przesuń indeks o długość napisu z liczbą powtórzeń oraz o jeden (litera)
        

    return result

def test(n):

    for i in range(n):
        randomString = "".join(random.choices(string.ascii_letters, k=10))#złączenie 10 wartości list losowo powybieranych liter z ascii_letters

        assert randomString == decompress(compress(randomString)), print(f"Błąd: \n{randomString},\n{decompress(compress(randomString))}") 
        
test(9999)
    


class test_compress(unittest.TestCase):

    def test_normal(self):
        self.assertTrue("AB2C3D4" == compress("ABBCCCDDDD"))

    def test_short(self):
         self.assertTrue("A" == compress("A"))

    def test_long(self):
        self.assertTrue("AB2C3D10" == compress("ABBCCCDDDDDDDDDD"))

class test_decompress(unittest.TestCase):

    def test_normal(self):
        self.assertTrue("ABBCCCDDDD" == decompress("AB2C3D4"))

    def test_short(self):
         self.assertTrue("A" == decompress("A"))

    def test_long(self):
        self.assertTrue("ABBCCCDDDDDDDDDD" == decompress("AB2C3D10"))


# unittest.main()

   



            
            

            