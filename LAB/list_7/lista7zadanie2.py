# Szymon Jaworski, zadanie nr 2 z listy 7

import unittest
import random

ones = {
    "1": "jeden",
    "2": "dwa",
    "3": "trzy",
    "4": "cztery",
    "5": "pięć",
    "6": "sześć",
    "7": "siedem",
    "8": "osiem",
    "9": "dziewięć"
}

tens = { 
    "1": "dziesięć",
    "2": "dwadzieścia",
    "3": "trzydzieści",
    "4": "czterdzieści",
    "5": "pięćdziesiąt",
    "6": "sześćdziesiąt",
    "7": "siedemdziesiąt",
    "8": "osiemdziesiąt",
    "9": "dziewięćdziesiąt"
}

hundreds = {
    "1": "sto",
    "2": "dwieście",
    "3": "trzysta",
    "4": "czterysta",
    "5": "pięćset",
    "6": "sześćset",
    "7": "siedemset",
    "8": "osiemset",
    "9": "dziewięćset"
}

thousands = { # dla uproszczenia tysiące są razem z "jednościami": 2000 -> "dwa tysiące"
    "1": "tysiąc",
    "2": "dwa tysiące",
    "3": "trzy tysiące",
    "4": "cztery tysiące",
    "5": "pięć tysięcy",
    "6": "sześć tysięcy",
    "7": "siedem tysięcy",
    "8": "osiem tysięcy",
    "9": "dziewięć tysięcy"
}

teens = {
    "11": "jedenaście",
    "12": "dwanaście",
    "13": "trzynaście",
    "14": "czternaście",
    "15": "piętnaście",
    "16": "szesnaście",
    "17": "siedemnaście",
    "18": "osiemnaście",
    "19": "dziewiętnaście",
}


def number_to_words(number: int | str) -> str:
    
    if not isinstance(number, (int, str)):
        raise TypeError("Podano zły typ danych!")

    number = str(number) # konwersja na str ułatwia iterację po cyfrach
    
    if not number.isdigit():
        raise ValueError("Nie podano liczby!")
    
    units = [
        ones,
        tens,
        hundreds,
        thousands
    ]

    units = units[::-1] # odwracamy, wyżej zapisane rosnąco dla czytelności

    result = ""

    # dla 11-19 pomijamy dwie ostatnie cyfry w pętli, żeby obsłużyć je słownikiem teens
    skip_last = 2 if number[-2:] in teens else 0
    
    # wycinamy odpowiedni fragment units, żeby dopasować rzędy wielkości do długości liczby
    for (digit, assign) in zip(number, units[len(units)-len(number):len(units)-skip_last]):
        result += assign.get(digit, "") + " " # get() ignoruje zera (zwraca pusty ciąg)

    if skip_last == 2: #dodajemy brakującą nastkę
        result += teens[number[-2:]]

    return result.strip()


class test_number_to_words(unittest.TestCase):

    def test_ones(self):
        self.assertTrue("trzy" == number_to_words("3"))    

    def test_tens(self):
        self.assertTrue("jedenaście" == number_to_words("11"))    

    def test_hundreds(self):
        self.assertTrue("sto dwadzieścia trzy" == number_to_words("123"))    

    def test_thousands(self):
        self.assertTrue("dwa tysiące trzysta dziesięć" == number_to_words("2310"))   


unittest.main()