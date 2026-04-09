def searchSmallest(arr):
    smallest = arr[0]
    smallest_index = 0
    for i in range (1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index

def selectionSort(arr):
    newArr = []
    for i in range(len(arr)):
        smallest = searchSmallest(arr)
        newArr.append(arr.pop(smallest))
    return newArr

print(selectionSort([5,3,6,2,10]))

# def busca_menor(arranjo):
#     menor = arranjo[0]
#     indice_menor = 0
#     for i in range(1, len(arranjo)):
#         if arranjo[i] < menor:
#             menor = arranjo[i]
#             indice_menor = i
#     return indice_menor

# def ordenacao_selecao(arranjo):
#     novo_arranjo = []
#     for i in range(len(arranjo)):
#         menor = busca_menor(arranjo)
#         novo_arranjo.append(arranjo.pop(menor))
#     return novo_arranjo

# print(ordenacao_selecao([5, 3, 6, 2, 10]))