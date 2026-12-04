# Szymon Jaworski, zadanie nr 7 z listy 6

def polyVal(x,*coeff): #*sprawia, że możemy wpisywać dowolną ilość argumentów pozycyjnych
    result = 0

    for i in range(len(coeff)):
        result += coeff[i]*x**i #dodajemy każdy x podniesony do potęgi i-tej pomnożony przez a

    return result

print(polyVal(2,1,1,1,1))
