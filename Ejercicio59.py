"""Gestión de estudiantes:
Crea una clase Estudiante con atributos como nombre, edad y calificaciones.
Crea una lista de objetos Estudiante.
Calcula el promedio de calificaciones de cada estudiante y el promedio general."""

class Estudiante:
    def __init__(self, nombre, edad, calificaciones):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = calificaciones
    def promedio_personal(self):
         promedio_per = sum(self.calificaciones) / len(self.calificaciones)
         return promedio_per
    def promedio_general(self):
        suma_promedios = 0
        for estudiante_obj in estudiante:
            suma_promedios += estudiante_obj.promedio_personal()
        return suma_promedios / len(estudiante)
        
    
estudiante =[ Estudiante("Carlos","17 años", [7,4,5]),
              Estudiante("Pedro", "16 años", [8,5,4]),
              Estudiante("Hector", "19 años", [9,4,5])]

for Estudiante in estudiante:
    promedio_personal = Estudiante.promedio_personal()
    print (f"el promedio personal de {Estudiante.nombre} es {promedio_personal:.2f}")
    
Promedio_General = Estudiante.promedio_general()
print (f"El promedio General es {Promedio_General:.2f}")

