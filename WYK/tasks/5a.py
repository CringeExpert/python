def normalization(weights: list|tuple) -> list[float]:

    if not isinstance(weights, (list,tuple)):
        raise TypeError("Podano zły typ danych!")
    
    if not all(isinstance(i,(int,float)) for i in weights):
        raise TypeError("W liście znajdują się dane o złym typie!")

    if any(i < 0 for i in weights):
        raise ValueError("Nie wszystkie wagi są nieujemne!")

    total = sum(weights)

    if weights == 0:
        raise ValueError("Suma wag musi być większa!")

    return [i/total for i in weights]

def expected_value(values: list | tuple, chances: list | tuple):

    if not isinstance(values, (list,tuple)):
            raise TypeError("Podano zły typ danych!")

    return sum(i*j for i,j in zip(values, chances))

def variance(values: list) -> float:
     

print(expected_value([1,2,3],normalization([1,2,3])))