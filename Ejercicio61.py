"""Registro de empleados:
Crea una clase Empleado con atributos como nombre, salario y departamento.
Crea una lista de objetos Empleado.
Implementa una función que dé un aumento de salario a todos los empleados de un departamento específico"""

class Empleado:
    def __init__(self, nombre, salario, departamento):
        self.nombre = nombre
        self.salario = salario
        self.departamento = departamento
        
    def aumento_salario (self):
            if self.departamento == "Contabilidad":
               self.salario += 1500
           
        
                
Lista_empleados = [
    Empleado("Carlos Gomez", 5000, "Contabilidad"),
    Empleado("Pedro Sanchez", 5000, "Contabilidad"),
    Empleado("Julio Rodriguez", 5000, "Contabilidad"),
    Empleado("Ernesto Sabato", 5000, "Contabilidad"),
    Empleado("Fabio Curlo", 5000, "Administracion"),
    Empleado("Pablo Crayon", 5000, "Finanzas"),
    Empleado("Carla Jorkio", 5000, "Logistica")
]

for empleado in Lista_empleados:
    empleado.aumento_salario()
    print(f"el nuevo salario de {empleado.nombre} del departamento de {empleado.departamento} es {empleado.salario}")
    

    