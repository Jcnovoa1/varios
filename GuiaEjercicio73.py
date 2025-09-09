"""Sintaxis Básica:

Variables y Tipos de Datos: int, float, str, bool, NoneType.
Operadores: Aritméticos, de comparación, lógicos, de asignación.
Entrada y Salida: input(), print().
Comentarios: Explicación de código.


Estructuras de Control de Flujo:

Condicionales: if, elif, else.
Bucles: for (con range, iterando sobre colecciones), while.
Sentencias de control de bucles: break, continue.

"""

"""Int = 6
Float = 6.5
Str = "Carlos"
Bool = False
NoneType = None

print("el tipo de dato de Int es",type(Int))
print("el tipo de dato de Float es",type(Float))
print("el tipo de dato de Str es", type(Str))
print("el tipo de dato de Bool es", type(Bool))
print("el tipo de dato de NoneType es", type(NoneType))"""

"""A= 2
B=6
C="Carlos"
D= None
E= False

print(A>B)
print(B>A)
#print(C>B) #Error
#print(D>B) #Error
#print(E>C) #Error"""

"""ingreseNombre = print(input("que nombre desea ingresar?"))"""

#Control de flujo

#1. Sentencias Condicionales (Toma de Decisiones)

# IF-IF ELSE-IF ELIF ELSE

#IF ELSE

"""A= 2
B=6
C="Carlos"
D= None
E= False

if A > B:
    print("True")
else:
    print("False")
    
if E > B:
    print("True")
else:
    print("False")"""
    
#IF ELIF ELSE

"""ingreseNumero = int(input("ingrese numero"))

if ingreseNumero > 3 and ingreseNumero < 6:
    print("es mayor a 3 y menor a 6")
elif ingreseNumero > 6 and ingreseNumero < 9:
    print("es mayor a 6 y menor a 9")
else:
    print("o es menor a 3 o es mayor de 9")"""
    
#2. Bucles (Iteración)

# For y While

"""# Iterar sobre una lista
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print(f"Me gusta la {fruta}.")

# Iterar sobre un rango de números
for i in range(5): # range(5) genera números del 0 al 4
    print(i)

# Iterar sobre una cadena de texto
cadena = "Python"
for caracter in cadena:
    print(caracter)"""
    
"""hogares = ["Departamento", "Casa", "Rancho"]
for hogar in hogares:
    print (f"el hogar es {hogar}")
    
for i in range(10):
    print (i)
    
cadena = "chimon"
for caracter in cadena:
    print(caracter)
    
for i in range (100):
    print (i-1)

for i in range (100):
    print (i+1)"""
    
"""i=0
while i < 100:
    print(i+1)
    i+=1"""

"""contador = 0
while contador < 5:
    print(f"Contador: {contador}")
    contador += 1 # Es crucial actualizar la condición para que el bucle termine"""

    
#3. Sentencias de Control de Bucles

# Break & Continue

"""for i in range(10):
    if i == 5:
        break # El bucle se detendrá cuando i sea 5
    print(i) # Imprime 0, 1, 2, 3, 4
    
for i in range(5):
    if i == 2:
        continue # Cuando i sea 2, salta el print y pasa a la siguiente iteración
    print(i) # Imprime 0, 1, 3, 4"""
    
"""nombres = ["carlos","pedro","julio","carmen"]

for nombre in nombres:
    if nombre == "pedro":
       break
    print(nombre)
    
for nombre in nombres:
    if nombre == "pedro":
       continue
    print(nombre)"""



#4. pass (Sentencia Nula)

"""if True:
    pass # No hace nada, pero la sintaxis del 'if' requiere algo aquí

def funcion_futura():
    pass # Placeholder para una función que será implementada más tarde"""

#5. try-except-finally (Manejo de Excepciones)

"""try:
    resultado = 10 / 0 # Esto generará un error ZeroDivisionError
except ZeroDivisionError:
    print("¡Error: División por cero!")
except TypeError:
    print("¡Error: Tipo de dato incorrecto!")
else:
    print("La operación se realizó con éxito. Resultado:", resultado)
finally:
    print("Este bloque siempre se ejecuta.")"""
    
""" Pedimos al usuario que ingrese su edad
entrada_usuario = input("Por favor, ingresa tu edad: ")

try:
    # Intentamos convertir la entrada a un número entero
    edad = int(entrada_usuario)
    print(f"Tu edad es: {edad} años.")
except ValueError:
    # Si la conversión falla (porque no es un número), se ejecuta este bloque
    print("¡Error! La edad debe ser un número válido.")
    print("Por favor, inténtalo de nuevo con solo dígitos.")
finally:
    print("Gracias por usar el programa.")"""


    

    




    
    