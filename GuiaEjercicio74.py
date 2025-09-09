"""Colecciones de Datos:

Listas: Creación, acceso, modificación, métodos comunes (append, extend, insert, remove, pop, sort, reverse).
Tuplas: Inmutabilidad, cuándo usarlas.
Conjuntos (Sets): Operaciones de conjuntos, eliminación de duplicados.
Diccionarios: Creación, acceso, modificación, métodos comunes (keys, values, items).

Funciones:

Definición de funciones: def, parámetros, valores de retorno.
Ámbito de las variables: Local y global.
Argumentos por defecto y argumentos de palabra clave.
*args y **kwargs: Manejo de un número variable de argumentos."""

"""Lista = ["Pedro","Carlos"]

ingresarNombre = input("ingrese nombre")
Lista.append(ingresarNombre)

print (f"lista 1:", (Lista))

Lista.remove(ingresarNombre)

print (f"lista 2:", (Lista))

Lista.insert(2,ingresarNombre)

print (f"lista 3:" , Lista)

Lista.pop(2)

print (f"lista 4:" , Lista)

Lista.sort()

print (f"lista 5:" , Lista)

Lista.reverse()

print (f"lista 6:" , Lista)"""


"""Tuplas: Inmutabilidad, cuándo usarlas."""

"""tupla = (2,4,5,"carlos")

print (tupla[1])

tupla2 = tupla + ("pablo",5,6,"pedro")

print(tupla2)

print(len(tupla2))

print(tupla2.index("pedro"))"""

"""Conjuntos (Sets): Operaciones de conjuntos, eliminación de duplicados.
"""

set = {1,2,3,4,5}

set.remove(5)

print(set)

set.add("Carlos")

print(set)

set.clear()

print(f"(el set esta vacio", set)
