from ejercicio2 import Pila

def invertir_lista(lista):
    pila = Pila()

    for elemento in lista:      #primero apilo los elementos
        pila.insertar(elemento)
    listainvertida =[]          #creo una nueva lista para guardar los elementos invertidos
    while not pila.esta_vacia(): #mientras la pila no este vacia
        elemento = pila.quitar() #saco el elemento de la pila
        listainvertida.append(elemento) #saco los elementos de la pila y los agrego a la nueva lista
    return listainvertida #retorno la lista invertida

print (invertir_lista([1,2,3,4,5,6,7,8,9,10]))