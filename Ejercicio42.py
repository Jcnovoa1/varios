"""Listas:

Crea una lista de nombres y luego imprime cada nombre en la lista utilizando un bucle for.
Agrega más nombres a la lista y luego elimina algunos nombres.
También puedes probar con otras operaciones de listas, como ordenar, buscar y acceder a elementos específicos.
Este ejercicio te introducirá al concepto de listas en Python y cómo manipular colecciones de datos."""

Lista = ["Carlos", "Pedro", "Guillermo"]

Lista.append("Eugenio")
Lista.remove("Carlos")
Lista.sort()
Indice = Lista.index("Guillermo")
Cuenta = Lista.count("Guillermo")

for nombre in Lista:
    print(nombre)
    
print(Lista[1])
print(Cuenta)
print(Indice)
print(len(Lista))