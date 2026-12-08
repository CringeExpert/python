# Szymon Jaworski, zadanie nr 4 z listy 7

# from itertools import permutations

# def get_permutations(items: list) -> list[list]:
    
#     if not isinstance(items, list):
#         raise TypeError("Argument musi być listą!")

#     permutations = [[]] # zaczynamy od jednej pustej permutacji

#     for item in items: # bierzemy każdy kolejny element z listy wejściowej

#         new_permutations = []

#         for perm in permutations: # dla każdej dotychczas ułożonej permutacji

#             for i in range(len(perm) + 1): # wstawiamy nowy element na każdą możliwą pozycję
#                 new_permutations.append(perm[:i] + [item] + perm[i:])
                
#         permutations = new_permutations # nadpisujemy listę nowym, dłuższym pokoleniem

#     return permutations

# print(get_permutations([1,2,3]))