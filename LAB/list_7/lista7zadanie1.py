# Szymon Jaworski, zadanie nr 1 z listy 7

import unittest


#trzy słowniki, w jednościach jest dziesięć,
jednosci = {
    "jeden":1,
    "dwa":2,
    "trzy":3,
    "cztery":4,
    "pięć":5,
    "sześć":6,
    "siedem":7,
    "osiem":8,
    "dziewięć":9
    }

nastki = {
    "jedenaście":11,
    "dwanaście":12,
    "trzynaście":13,
    "czternaście":14,
    "piętnaście":15,
    "szesnaście":16,
    "siedemnaście":17,
    "osiemnaście":18,
    "dziewętnaście":19
}

dziesatki = {
    "dziesięć":10,
    "dwadzieścia":20,
    "trzydzieści":30,
    "czterdzieści":40,
    "pięćdziesiąt":50,
    "sześćdziesiąt":60,
    "siedemdziesiąt":70,
    "osiemdziesiąt":80,
    "dziewięćdziesiąt":90,
}



def zamien(input) -> int:

    if isinstance(input, str) and input: #zabezpieczenie przed błednym typem danych
        input = input.strip().split() #podzielenie inputa

    else:
        raise TypeError("Podano zły typ danych!")

    result = 0
    for i in range(len(input)): #dla każdego słowa dodaj do wyniku liczbę jeśli jest taki klucz
        result += dziesatki.get(input[i],0) + nastki.get(input[i],0) + jednosci.get(input[i],0)

    if result == 0:
        raise ValueError("Podano złą wartość!")

    return result

# input = input("Podaj liczbę: ")

class test_zamien(unittest.TestCase):

    def test_jednosc(self):
        self.assertTrue(1 == zamien("jeden"))    

    def test_nastka(self):
        self.assertTrue(11 == zamien("jedenaście"))    

    def test_dziesiatka(self):
        self.assertTrue(10 == zamien("dziesięć"))    

    def test_dziesiatka_jednosc(self):
        self.assertTrue(32 == zamien("trzydzieści dwa"))   
    
unittest.main()