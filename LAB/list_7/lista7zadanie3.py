# Szymon Jaworski, zadanie nr 3 z listy 7

import re
import unittest

def password_check(password: str) -> bool:

    if not isinstance(password, str): # odrzucamy inne typy niż string
        raise TypeError("Podano zły typ danych!")

    if len(password) < 6 or len(password) > 16: # dozwolona długość hasła to 6-16 znaków
        return False

    #re.search szuka w całym stringu, a re.match tylko od jego początku (jeśli od razu nie napotka dopasowania to zwraza None)

    if not re.search(r"[a-z]", password): # brak małej litery
        return False

    if not re.search(r"[A-Z]", password): # brak wielkiej litery
        return False

    if not re.search(r"[0-9]", password): # brak cyfry
        return False
    
    if not re.search(r"[$#@]", password): # brak znaku specjalnego ze zbioru [$#@]
        return False

    return True

class test_password_check(unittest.TestCase):

    def test_too_short(self):
        self.assertFalse(password_check("aZ0$1"))

    def test_too_long(self):
        self.assertFalse(password_check("aZ0$1aZ0$1aZ0$1--"))

    def test_no_digit(self):
        self.assertFalse(password_check("aZ$$$$"))

    def test_no_special_character(self):
        self.assertFalse(password_check("aZ0111"))

    def test_valid(self):
        self.assertTrue(password_check("aZ0$1_aZ0$1"))

unittest.main()