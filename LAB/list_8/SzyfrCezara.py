# Szymon Jaworski, zadanie nr 2 z listy 8

import unittest

def przesun(litera: str, przesuniecie: int) -> str:
    if not litera.isalpha(): 
        return litera

    baza = ord("A") if litera.isupper() else ord("a") #jeśli litera jest duża to baza startuje od jej indeksu, w przeciwnym wypadku 
    zakres = 26 

    # 1. sprowadzamy kod litery do zakresu 0-25
    # 2. dodajemy przesuniecie
    # 3. zawijamy wartość poprzez modulo 
    # 4. wracamy do poprzedniego zakresu
    nowy_kod = (ord(litera) - baza + przesuniecie) % zakres + baza
    return chr(nowy_kod)

def szyfruj(tekst: str, przesuniecie:int) -> str:
    return "".join(przesun(char,przesuniecie) for char in tekst) #dla każdego znaku, przesuń go, i połącz w string

def odszyfruj(tekst: str, przesuniecie:int) -> str:
    return "".join(przesun(char,-przesuniecie) for char in tekst) #odejmujemy przesunięcie

class test_szyfr(unittest.TestCase):

    def test_szyfrowanie_znaki_zawijanie(self):
        self.assertTrue(odszyfruj(szyfruj("a$#,Z2",1),1) == "a$#,Z2")

unittest.main()