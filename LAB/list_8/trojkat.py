# Szymon Jaworski, zadanie nr 1 z listy 8

def trojkat_czy_istnieje(a: int | float,b: int | float,c: int | float) -> bool:
    """Funkcja zwraca informację czy trójkąt o podanych bokach istnieje"""

    a, b, c = sorted((a,b,c)) #posortowane aby wiedzieć jakiej wielkości są boki
    
    if a <= 0 or a + b <= c: #zwróć False jeśli najmniejszy bok jest mniejszy bądź równy zeru lub jeśli suma dwóch mniejszych boków jest mniejsza niż największy bok
        return False

    return True #Inaczej True

def obwod(a: int | float,b: int | float,c: int | float) -> float: #"propozycje" typów zmiennych wejściowych i wyjściowych
    """Funkcja zwraca obwód trójkąta o bokach a, b, c""" #komentarz pojawiający się w help()
    if not trojkat_czy_istnieje(a,b,c):
        return "Nie można zbudować trójkąta z takich boków!"
    
    return a+b+c

def pole(a: int | float,b: int | float,c: int | float) -> float:
    """Funkcja zwraca pole trójkąta o bokach a, b, c"""
    if trojkat_czy_istnieje(a,b,c) == False:
                return "Nie można zbudować trójkąta z takich boków!"

    obw_pol = obwod(a,b,c)/2
    return (obw_pol*(obw_pol - a)*(obw_pol - b)*(obw_pol- c))**0.5 #wzór herona

def rodzaj_trojkata_boki(a: int | float,b: int | float,c: int | float) -> str:
    """Funkcja zwraca rodzaj trójkąta (boków) o długościach boków a, b, c: równoboczny | równoramienny | różnoboczny"""

    

    boki_rozne = len({a,b,c}) #dzięki zbiorowi pozbędziemy się duplikatów, ilość wartości pozwoli nam określić typ trójkąta  

    if not trojkat_czy_istnieje(a,b,c):
        return "Nie można zbudować trójkąta z takich boków!"
    
    elif boki_rozne == 1:
        return "równoboczny"

    elif boki_rozne == 2:
        return "równoramienny"

    else:
        return "różnoboczny"
    

def rodzaj_trojkata_katy(a: int | float,b: int | float, c: int | float) -> str:
    """Funkcja zwraca rodzaj trójkąta (kątów) o długościach boków a, b, c: prostokatny, ostrokatny, rozwartokatny"""

    if not trojkat_czy_istnieje(a,b,c):
                return "Nie można zbudować trójkąta z takich boków!"

    a, b, c = sorted((a**2,b**2,c**2)) #przypisane ponownie dla czytelności, posortowane żebyśmy wiedzieli że c jest największym bokiem
    
    if a + b > c: #największy kąt ma mniej niż 90 stopni
        return "ostrokątny"

    elif a + b == c:#największy kąt to 90 stopni
        return "prostokątny"

    else:
        return "rozwartokątny" #reszta przypadków: największy kąt ma więcej niż 90 stopni