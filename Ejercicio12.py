"""Escribí un programa que solicite al usuario ingresar un número con decimales y almacenalo en una variable. A continuación, el programa debe solicitar al usuario que ingrese un número entero y guardarlo en otra variable. En una tercera variable se deberá guardar el resultado de la suma de los dos números ingresados por el usuario. Por último, se debe mostrar en pantalla el texto “El resultado de la suma es [suma]”, donde “[suma]” se reemplazará por el resultado de la operación."""

numero_decimal = float(input("ingresa numero con decimal"))
numero_entero = int(input("ingresa numero entero"))

suma = numero_decimal + numero_entero


print("El resultado de la suma es " + str(suma))