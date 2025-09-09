"""Escribí un programa que solicite al usuario el ingreso de dos números diferentes y muestre en pantalla al mayor de los dos."""

numero1 = int(input("ingrese numero 1"))
numero2 = int(input("ingrese numero 2"))

def Numero_mayor () :
    if numero1 > numero2:
        print(numero1)
    else:
        print(numero2)
        
Numero_mayor ()
    