#Capitulo 4  do livro -> DC
# Forma tradicional em Loop
# def soma(lista):
#     total = 0
#     for x in lista:
#         total = total + x
#     return total

def soma(lista):
    if lista == []:
        return 0
    else:
        return lista[0] + soma(lista[1:])

arr = [1,2,3,4,5,6,7]
print(soma(arr))