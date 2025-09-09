"""Operador	Significado	Ejemplo	Resultado
>	Mayor que	5 > 3	True
<	Menor que	2 < 7	True
==	Igual que	4 == 4	True
!=	No igual que	6 != 8	True
>=	Mayor o igual que	9 >= 9	True
<=	Menor o igual que	1 <= 0	False"""

x = 10
y = 5

print(x > y)  # Imprime True
print(x < y)  # Imprime False
print(x == y)  # Imprime False
print(x != y)  # Imprime True
print(x >= y)  # Imprime True
print(x <= y)  # Imprime False

"""Operador	Significado	Ejemplo	Resultado
and	Verdadero si ambas expresiones son verdaderas	(5 > 3) and (2 < 7)	True
or	Verdadero si al menos una expresión es verdadera	(5 < 3) or (2 < 7)	True
not	Invierte el valor de una expresión	not (5 < 3)	True"""

a = True
b = False

print(a and b)  # Imprime False
print(a or b)  # Imprime True
print(not a)  # Imprime False