"""Escribí un programa que solicite al usuario el ingreso de una temperatura en escala Fahrenheit (debe permitir decimales) y le muestre el equivalente en grados Celsius. La fórmula de conversión que se usa para este cálculo es: _Celsius = (5/9) * (Fahrenheit-32)_"""

Temperatura_Fahrenheit = float(input("Ingresar Temperatura en Fahrenheit"))

Conversion_A_Celcius = (Temperatura_Fahrenheit- 32) * 5 / 9

print ("Los grados Celcius son " + str(Conversion_A_Celcius))