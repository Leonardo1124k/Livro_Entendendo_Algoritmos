# Todos os códigos/algoritmos desenvolvidos neste livro iremos digitar em inglês ao invés do português do livro.

# def binary_search (list, item):
#     low = 0
#     high = len(list) - 1
    
#     while low <= high:
#         middle = (low + high) // 2
#         kick = list[middle]
#         if kick == item:
#             return middle
#         if kick > item:
#             high = middle - 1
#         else:
#             low = middle + 1
#     return None

# my_list = [1,3,5,7,9]

# print(binary_search(my_list, 5)) # -> 1
# print(binary_search(my_list, 6)) # -> None

def busca_binaria(lista, item):
    baixo = 0
    alto = len(lista) - 1
    
    while baixo <= alto:
        meio = (baixo + alto) // 2
        chute = lista[meio]
        if chute == item:
            return meio
        elif chute > item:
            alto = meio - 1
        else:
            baixo = meio + 1
    return None

minha_lista = [1, 3, 5, 7, 9]

print(busca_binaria(minha_lista, 3)) # -> 1
print(busca_binaria(minha_lista, 6)) # -> None