"""Crea una función llamada verificar_paridad.
Pide al usuario que ingrese un número.
La función debe imprimir "El número es par" si el número es divisible por 2, y "El número es impar" si no lo es.
La validación debe asegurarse de que el usuario ingrese un número válido."""

def verificar_paridad():
    numero = int(input("ingrese numero"))
    if numero % 2 == 0:
        print ("el numero es par") 
    else:
       print("el numero es impar") 

verificar_paridad()