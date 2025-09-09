"""Escribí un programa para solicitar al usuario tres números y mostrar en pantalla al menor de los tres."""

numero1 = int(input("ingresa el primer numero"))
numero2 = int(input("ingresa el segundo numero"))
numero3 = int(input("ingresa el tercer numero"))

lista = [numero1, numero2, numero3]

numero_mas_pequeño = min(lista)

print(numero_mas_pequeño)