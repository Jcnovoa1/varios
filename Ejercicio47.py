"""Calculadora:

Crea una calculadora que pueda realizar operaciones básicas (+, -, *, /) y operaciones más avanzadas (potencia, raíz cuadrada, etc.).
Utiliza funciones para modularizar el código y hacerlo más fácil de mantener.
Este proyecto te ayudará a practicar el uso de funciones y operadores en Python y a crear un programa útil y práctico."""


import math

def calculadora():
    while True:
        ingresar_opcion = int(input("Ingresar opción: 1-Suma, 2-Resta, 3-Multiplicación, 4-División, 5-Potencia Cuadrada, 6-Raíz Cuadrada, 7-Salir: "))

        if ingresar_opcion == 7:
            print("Saliendo de la calculadora...")
            break

        numero1 = float(input("Ingrese número 1: "))
        if ingresar_opcion in (1, 2, 3, 4):
            numero2 = float(input("Ingrese número 2: "))

        if ingresar_opcion == 1:
            print("Resultado:", numero1 + numero2)
        elif ingresar_opcion == 2:
            print("Resultado:", numero1 - numero2)
        elif ingresar_opcion == 3:
            print("Resultado:", numero1 * numero2)
        elif ingresar_opcion == 4:
            print("Resultado:", numero1 / numero2)
        elif ingresar_opcion == 5:
            print("Resultado:", numero1 ** 2)  # Corrección: potencia cuadrada
        elif ingresar_opcion == 6:
            print("Resultado:", math.sqrt(numero1))
        else:
            print("Opción inválida.") #se agrega una opcion para cuando no se ingresa un numero del 1 al 7.

calculadora()
            