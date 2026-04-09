def maximo(lista):
    if len(lista) == 2:
        return lista[0] if lista[0] > lista[1] else lista[1]
    sub_max = maximo(lista[1:])
    return lista[0] if lista[0] > sub_max else sub_max

# def maximo(lista):
#     if len(lista) == 2:
#         if lista[0] > lista[1]:
#             return lista[0] 
#    s     else:
#             return lista[1]
#     sub_max = maximo(lista[1:])
#     if lista[0] > sub_max:
#         return lista[0] 
#     else:
#         return sub_max


arr = [7,54,3,6]
print(maximo(arr))