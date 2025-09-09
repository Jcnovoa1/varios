"""Escribir un programa en Python que pida al usuario que ingrese las medidas de la base y la altura de un rectángulo y muestre:

1.El perímetro del rectángulo
2.El área del rectángulo"""


base = int(input("ingresar base"))
altura = int(input("ingresar altura"))

perimetro = base*2 +altura*2
area = base*altura

print (perimetro)
print (area)
