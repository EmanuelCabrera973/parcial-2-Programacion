#Implemente dichas(lifo - fifo) estructuras en python, explicando cada una de sus operaciones

class Pila:               #lifo
    def __init__(self):      # constructor
        self.elementos = []

    def size(self):                 #tamano de la lista
        return len(self.elementos)
    
    def insertar(self,elemento):    # insertar elemento al final de la lista
        self.elementos.append(elemento)

    def quitar(self):           # eliminar el ultimo elemento de la lista
        if len(self.elementos) != 0:
            return self.elementos.pop()
        else :
            return print("lista vacia")
    
    def esta_vacia(self):       # verificar si la lista esta vacia
        if len(self.elementos) == 0:
            return True
        else:
            return False
    
    def inspeccionar(self):     # ver el ultimo elemento de la lista
        if len(self.elementos) == 0:
            print ("lista vacia")
        else:
            return self.elementos[-1]
    def mostrar(self):           # mostrar todos los elementos de la lista
        return print(self.elementos)
        
class Cola:                  #fifo
    def __init__(self):      # constructor
        self.items = []
    
    def estavacia(self):    # verificar si la lista esta vacia
        if len (self.items) == 0:
            return True
        else:
            return False
    
    def encolar(self,elemento):   # insertar elemento al final de la lista
        return self.items.append(elemento)
    
    def desencolar(self):         # eliminar el primer elemento de la lista
        if len(self.items) != 0:
            return self.items.pop(0)
    
    def size(self):               # tamano de la lista
        return len(self.items)
    
    def inspeccionar(self):       # ver el primer elemento de la lista
        if len(self.items) != 0:
            return self.items[0]
    
    def mostrar(self):           # mostrar todos los elementos de la lista
        return print(self.items)

print ("pila")       
pila = Pila()
pila.insertar(1)
pila.insertar(2)
pila.insertar(3)
pila.mostrar()
print(pila.inspeccionar())
pila.quitar()
print(pila.inspeccionar())

print ("cola")
cola = Cola()
cola.encolar(1)
cola.encolar(2)
cola.encolar(3)
cola.mostrar()
print(cola.inspeccionar())
cola.desencolar()
print(cola.inspeccionar())

