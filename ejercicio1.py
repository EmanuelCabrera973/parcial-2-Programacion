#Escriba una función en Python que tenga complejidad O(n) y cuente el número de 
# elementos pares en una lista

def contar_pares(lista):
    pares = 0
    for numero in lista:
        if numero % 2 == 0:
            pares += 1
    return pares


print (contar_pares([1,2,3,4,5,6,7,8,9,10,11,12]))
