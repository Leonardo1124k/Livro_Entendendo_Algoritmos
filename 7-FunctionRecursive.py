def recursiveCount(lista):
    if lista == []:
        return 0
    else:
        return 1 + recursiveCount(lista[1:])
    

arr = [1,2,3,4]
print(recursiveCount(arr))