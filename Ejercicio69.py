"""Crear una clase llamada Persona.
Con los siguientes atributos privados:
•nombre
•edad
•dni
Y los siguientes métodos públicos:
•mostrar_edad(): retorna la edad de la persona
•es_mayor_edad(): retorna True si edad es mayor o igual a 18, o False si es menor a 18.
El método constructor __init__ de la clase debe recibir y asignar los valores a cada uno
de los atributos privados de la clase."""

class Persona:
    def __init__(self,nombre,edad,dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni
        
def mostrar_edad ():
    print(Persona1.edad)

def es_mayor_edad ():
    if Persona1.edad >= 18:
        print("True")
    else:
        print("False")
        
Persona1 = Persona("Carlos", 17, 38943434)

mostrar_edad()
es_mayor_edad()