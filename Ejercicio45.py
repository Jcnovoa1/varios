"""Alcance de las variables:

Crea un programa que tenga variables globales y locales.
Intenta acceder a las variables desde diferentes partes del programa y observa cómo se comportan.
Este ejercicio te ayudará a comprender el concepto de alcance de las variables en 
Python y cómo evitar errores relacionados con el acceso a variables."""

Nombre = "Carlos"
Numero = 2

def programa ():
    Trabajo = "Ferretero"
    Edad = 7
    if Trabajo == "Ferretero":
        print (Nombre)
        return Trabajo
    
        
Trabajo = programa()
print(Trabajo)

"""2. Retornar el valor de la variable desde la función: Si solo necesitas el valor de Trabajo para usarlo en otra parte del 
programa, puedes retornarlo desde la función y asignarlo a una variable global."""

