from ejercicio2 import Pila

def balancea2(cadena):
    pila = Pila()
    pares = {')': '(', ']': '[', '}': '{'}

    for c in cadena:
        if c in '({[':
            pila.insertar(c)
        elif c in ')}]':
            if pila.esta_vacia():
                return False  
            else:
                tope = pila.quitar()  # guarda lo quitado
                if tope != pares[c]:  # compara lo quitado con el par
                    return False     
    
    # Al final, debe estar vacía para estar balanceada
    return pila.esta_vacia()

# Pruebas
print(balancea2("((a+b)*[c-d])"))  # True
print(balancea2("{a+b*(c-d)}"))    # True  
print(balancea2("[a+b*(c-d)]"))    # True
print(balancea2("([)]"))           # False 
print(balancea2("((()"))           # False 