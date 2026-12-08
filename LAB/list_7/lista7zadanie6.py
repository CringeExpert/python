# Szymon Jaworski, zadanie nr 6 z listy 7

import unittest

def NWD(a:int, b:int) -> int:

    while b != 0: #dopóki reszta z dzielenia nie jest równa 0, "przesuwaj wartości" a = b, b = reszta
        a, b = b, a % b

    return a

print(NWD(15,20))

class test_NWD(unittest.TestCase):

    def test_a_gt_b(self):
        self.assertTrue(5 == NWD(20, 15))
        self.assertTrue(5 == NWD(120, 35))

    def test_a_lt_b(self):
        self.assertTrue(5 == NWD(15, 20))
        self.assertTrue(5 == NWD(35, 120))

unittest.main()