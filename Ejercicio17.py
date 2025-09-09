"""Escribí un programa que solicite al usuario un número y le reste el 15%, almacenando todo en una única variable. A continuación, mostrar el resultado final en pantalla."""

# Solicitar al usuario un número
numero = float(input("Ingrese un número: "))  # Usa float si quieres permitir decimales

# Calcular el 15% y restarlo
numero_menos_quince_por_ciento = numero - (numero * 0.15)

# Mostrar el resultado
print(numero_menos_quince_por_ciento)
