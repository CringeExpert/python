# Szymon Jaworski, zadanie nr 5 z listy 7

import unittest

def rgb_to_hsv(r: int, g: int, b: int) -> tuple:

    if not all(isinstance(x, (int, float)) for x in (r, g, b)):
        raise TypeError("Wartości RGB muszą być liczbami!")

    if not all(0 <= x <= 255 for x in (r, g, b)): # jeśli którakolwiek wartość wykracza poza zakres, zgłoś błąd
        raise ValueError("Podane kolory wykraczają poza zakres! (0-255)")

    r, g, b = (x / 255 for x in (r, g, b)) # znormalizowane wartości (zakres 0.0 - 1.0)

    # realizacja wzorów:
    val_max = max(r, g, b)
    val_min = min(r, g, b)
    diff = val_max - val_min # rozpiętość między najjaśniejszą a najciemniejszą składową

    if diff == 0: # dla bieli, czerni i odcieni szarości odcień (hue) jest zerowy
        hue = 0.0

    elif val_max == r: # dominuje czerwień 
        hue = ((g - b) / diff % 6) * 60

    elif val_max == g: # dominuje zieleń 
        hue = ((b - r) / diff + 2) * 60

    elif val_max == b: # dominuje niebieski
        hue = ((r - g) / diff + 4) * 60
    
    value = val_max # jasność (value) to maksymalna znormalizowana wartość
    saturation = 0 if value == 0 else diff / value # zabezpieczenie przed dzieleniem przez 0 dla czerni

    return (hue, saturation, value)


class test_rgb_to_hsv(unittest.TestCase):

    def test_primary_colors(self):
        self.assertEqual((0.0, 1.0, 1.0), rgb_to_hsv(255, 0, 0)) # czysty czerwony
        self.assertEqual((120.0, 1.0, 1.0), rgb_to_hsv(0, 255, 0)) # czysty zielony
        self.assertEqual((240.0, 1.0, 1.0), rgb_to_hsv(0, 0, 255)) # czysty niebieski

    def test_black_and_white(self):
        self.assertEqual((0.0, 0, 0.0), rgb_to_hsv(0, 0, 0)) # czerń (brak nasycenia i jasności)
        self.assertEqual((0.0, 0.0, 1.0), rgb_to_hsv(255, 255, 255)) # biel (maksymalna jasność, brak nasycenia)

unittest.main()