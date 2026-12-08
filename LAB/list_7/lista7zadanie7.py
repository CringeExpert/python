# Szymon Jaworski, zadanie nr 7 z listy 7

import unittest

keys = {"a" : "y",
         "e" : "i",
         "i" : "o", 
         "o" : "a",
         "y" : "e"}

def encrypt(text:str, keys:dict, reversed:bool=False) -> str:

    if reversed == True: #Zamień kolejnością wartości i klucze jeśli reverse == True
        keys = {v: k for k,v in keys.items()}

    return "".join(keys.get(char,char) for char in text) #doklejaj do stringa wartości o pozycji znaku (klucz) w słowniku, jeśli brak takiego znaku (klucza) to dodaj niezmienony znak



print(encrypt("to jest moj tekst",keys))

print(encrypt("ta jist maj tikst",keys,reversed=True))

class test_encrypt(unittest.TestCase):

    def test_normal(self):
        self.assertTrue(encrypt("to jest moj tekst", keys) == "ta jist maj tikst")

    def test_reversed(self):
        self.assertTrue(encrypt("ta jist maj tikst", keys, reversed=True) == "to jest moj tekst")

    def test_double(self): #w zasadzie trochę bezużyteczny tekst, bo jeśli wyniki dwóch poprzednich testów będą pozytywne to to również
        self.assertTrue(encrypt(encrypt("to jest moj tekst", keys), keys, reversed=True) == "to jest moj tekst")
            
unittest.main()
