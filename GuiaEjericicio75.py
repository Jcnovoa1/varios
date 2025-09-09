"""Funciones:

Definición de funciones: def, parámetros, valores de retorno.
Ámbito de las variables: Local y global.
Argumentos por defecto y argumentos de palabra clave.
*args y **kwargs: Manejo de un número variable de argumentos."""

"""Módulos y Paquetes:

Importar módulos: import, from ... import.
Exploración de la Librería Estándar de Python: Ej. math, random, datetime."""


"""--------------------------------------------------------------------------"""

"""Definición de funciones: def, parámetros, valores de retorno."""

"""En Python, una función es un bloque de código reutilizable que realiza una tarea específica. La palabra clave def se usa para definir una función.

def: La palabra clave que indica el inicio de la definición de una función.

Parámetros: Son las variables que la función espera recibir cuando se le llama. Actúan como marcadores de posición dentro de la función.

Valores de Retorno: Es el valor que la función devuelve al final de su ejecución. Se usa la palabra clave return. Si una función no tiene una sentencia return, devuelve None por defecto."""

# Definimos una función llamada 'saludar' que toma un parámetro 'nombre'
def saludar(nombre):
    # La función devuelve un saludo personalizado
    return f"Hola, {nombre}. ¡Bienvenido!"

# Llamamos a la función y almacenamos el valor de retorno en una variable
mensaje = saludar("Ana")
print(mensaje)  # Salida: Hola, Ana. ¡Bienvenido!

# Definimos una función que no devuelve nada explícitamente
def imprimir_saludo(nombre):
    print(f"Hola, {nombre}.")

# Llamamos a la función
imprimir_saludo("Juan") # Salida: Hola, Juan.

"-------------------------------"

"""Ámbito de las Variables (Local y Global)
El ámbito de una variable se refiere a la parte del programa donde se puede acceder a esa variable.

Ámbito local: Una variable definida dentro de una función solo es accesible dentro de esa función.

Ámbito global: Una variable definida fuera de cualquier función es accesible desde cualquier parte del programa, incluyendo dentro de las funciones. Para modificar una variable global dentro de una función, debes usar la palabra clave global."""

# Variable global
nombre_global = "Mundo"

def mi_funcion():
    # Variable local
    nombre_local = "Python"
    print(f"Desde la función: {nombre_local}")
    print(f"Accediendo a la variable global: {nombre_global}")

def modificar_global():
    # Usamos 'global' para indicar que queremos modificar la variable global
    global nombre_global
    nombre_global = "Nuevo Mundo"
    print(f"Variable global modificada: {nombre_global}")

mi_funcion()
# Salida:
# Desde la función: Python
# Accediendo a la variable global: Mundo

print(f"Desde fuera de la función: {nombre_global}") # Salida: Desde fuera de la función: Mundo

modificar_global()
# Salida: Variable global modificada: Nuevo Mundo

print(f"Después de modificar: {nombre_global}") # Salida: Después de modificar: Nuevo Mundo
# Esto generaría un error porque 'nombre_local' no está en este ámbito
# print(nombre_local)

"-----------------"
"""Argumentos por defecto y argumentos de palabra clave."""
"""Argumentos por defecto: Permiten asignar un valor predeterminado a un parámetro. Si el usuario no proporciona un valor para ese parámetro, se usará el valor por defecto. Esto hace que las funciones sean más flexibles. Los parámetros con valores por defecto deben ir después de los parámetros sin valores por defecto.

Argumentos de palabra clave: Permiten pasar argumentos a una función especificando su nombre, en lugar de depender del orden posicional. Esto mejora la legibilidad del código."""

# Función con un argumento por defecto
def presentar(nombre, rol="invitado"):
    return f"Hola, soy {nombre} y mi rol es {rol}."

# Usamos el valor por defecto para 'rol'
print(presentar("Carlos")) # Salida: Hola, soy Carlos y mi rol es invitado.

# Sobrescribimos el valor por defecto
print(presentar("Sofía", "administradora")) # Salida: Hola, soy Sofía y mi rol es administradora.

# Usamos argumentos de palabra clave para mayor claridad
print(presentar(rol="empleado", nombre="Pedro")) # Salida: Hola, soy Pedro y mi rol es empleado.

"""----------------"""
"""*args y **kwargs: Manejo de Argumentos Variables"""

"""Python ofrece una forma de pasar un número variable de argumentos a una función.

*args: Permite pasar un número variable de argumentos posicionales. Los argumentos se empaquetan en una tupla dentro de la función.

**kwargs: Permite pasar un número variable de argumentos de palabra clave. Los argumentos se empaquetan en un diccionario dentro de la función, donde las claves son los nombres de los argumentos."""

"""Ejemplo de *args"""
# La función 'sumar_numeros' puede tomar cualquier cantidad de números
def sumar_numeros(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sumar_numeros(1, 2, 3)) # Salida: 6
print(sumar_numeros(10, 20, 30, 40, 50)) # Salida: 150

"""Ejemplo de **kwargs"""

# La función 'mostrar_info' puede tomar cualquier cantidad de argumentos de palabra clave
def mostrar_info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_info(nombre="Luis", edad=30, ciudad="Madrid")
# Salida:
# nombre: Luis
# edad: 30
# ciudad: Madrid

mostrar_info(producto="ordenador", precio=1200)
# Salida:
# producto: ordenador
# precio: 1200


"""-------------------------"""
"""Módulos y Paquetes:

Importar módulos: import, from ... import.
Exploración de la Librería Estándar de Python: Ej. math, random, datetime."""


"""----------"""
"Importar módulos: import, from ... import"
"""En Python, un módulo es un archivo .py que contiene código (funciones, clases y variables) que puedes usar en otros programas. Esto te ayuda a organizar tu código y a reutilizarlo. Hay dos formas principales de importar módulos.

1. import nombre_del_módulo
Esta es la forma más común. Importa todo el módulo y para usar cualquier cosa de él, tienes que escribir el nombre del módulo seguido de un punto y el nombre de la función o variable.

Ventajas: Evita conflictos de nombres, ya que siempre sabes de qué módulo proviene una función.
Desventajas: Puede ser un poco más verboso.

Ejemplo:

"""
# Importa todo el módulo 'math'
import math

# Usa la función 'sqrt' del módulo 'math'
# math.sqrt(16) se lee como "la raíz cuadrada del módulo math"
print(math.sqrt(16))  # Salida: 4.0

# Usa la constante 'pi'
print(math.pi)        # Salida: 3.141592653589793

"""2. from nombre_del_módulo import nombre_de_la_función
Esta forma te permite importar funciones o variables específicas de un módulo directamente a tu espacio de nombres. No necesitas usar el nombre del módulo para llamarlas.

Ventajas: Es más conciso y claro si solo necesitas una o pocas funciones.
Desventajas: Puede causar conflictos de nombres si importas funciones que tienen el mismo nombre que otras en tu código.

Ejemplo:"""

# Importa solo la función 'sqrt' y la constante 'pi' del módulo 'math'
from math import sqrt, pi

# Las usas directamente sin el prefijo 'math.'
print(sqrt(25)) # Salida: 5.0
print(pi)       # Salida: 3.141592653589793

"""También puedes usar from nombre_del_módulo import * para importar todo el contenido del módulo, pero esto no se recomienda porque puede causar fácilmente conflictos de nombres y hace que sea difícil saber de dónde proviene cada función."""

"""----------"""
"""Exploración de la Librería Estándar de Python
La Librería Estándar de Python es una colección de módulos que vienen instalados con Python. No necesitas instalar nada extra para usarlos. Cubre una vasta gama de funcionalidades, desde operaciones matemáticas hasta manejo de fechas y redes.

Módulo math
El módulo math proporciona funciones y constantes matemáticas avanzadas.

Ejemplo:

"""import math

# Raíz cuadrada
print(math.sqrt(81))  # Salida: 9.0

# Potencia
print(math.pow(2, 3))   # Salida: 8.0

# Redondeo hacia abajo
print(math.floor(5.9))  # Salida: 5

# Seno (en radianes)
print(math.sin(math.pi / 2)) # Salida: 1.0

"""Módulo random
El módulo random se usa para generar números aleatorios y realizar selecciones al azar. Es muy útil para juegos, simulaciones y pruebas.

Ejemplo:

Python"""

import random

# Generar un entero aleatorio entre 1 y 10 (incluyendo ambos)
numero_aleatorio = random.randint(1, 10)
print(f"Número aleatorio: {numero_aleatorio}")

# Elegir un elemento al azar de una lista
frutas = ["manzana", "banana", "cereza"]
fruta_elegida = random.choice(frutas)
print(f"Fruta elegida al azar: {fruta_elegida}")

# Barajar una lista
random.shuffle(frutas)
print(f"Lista de frutas barajada: {frutas}")

"""Módulo datetime
El módulo datetime te permite trabajar con fechas, horas y lapsos de tiempo.

Ejemplo:

Python

"""import datetime

# Obtener la fecha y hora actuales
ahora = datetime.datetime.now()
print(f"Fecha y hora actuales: {ahora}")

# Crear una fecha específica
fecha_nacimiento = datetime.datetime(1990, 5, 15)
print(f"Fecha de nacimiento: {fecha_nacimiento.strftime('%Y-%m-%d')}")

# Obtener la diferencia entre dos fechas
hace_cinco_dias = ahora - datetime.timedelta(days=5)
print(f"Hace cinco días era: {hace_cinco_dias}")