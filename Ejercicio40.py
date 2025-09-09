"""Condicionales:

Escribe un programa que determine si un número ingresado por el usuario es positivo, negativo o cero.
Utiliza la estructura if-elif-else para tomar decisiones basadas en condiciones.
Este ejercicio te ayudará a comprender cómo funcionan las estructuras condicionales en Python y cómo tomar decisiones en tu código."""

Numero = int(input("ingrese numero"))

if Numero > 0:
    print("el numero es positivo")
elif Numero == 0:
    print("el numero es 0")
else:
    print("el numero es negativo")
    

