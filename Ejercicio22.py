"""Escribí un programa que le pida al usuario ingresar dos palabras y las guarde en dos variables,
y que luego imprima True si la primera palabra es menor que la segunda o False si no lo es."""



def verificar(): 
    palabra1 = input("ingrese palabra 1")
    palabra2= input("ingrese palabra 2")
    if palabra1 > palabra2:
        print("TRUE")
    else:
        print("FALSE")
        

verificar()