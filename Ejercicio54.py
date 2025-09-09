"""1. Clase Círculo

Crea una clase llamada Círculo que tenga un atributo radio.
Añade un método llamado calcular_area() que calcule y devuelva el área del círculo (área = pi * radio^2).
Añade un método llamado calcular_circunferencia() que calcule y devuelva la circunferencia del círculo (circunferencia = 2 * pi * radio).
Crea una instancia de la clase Círculo con un radio de 5 y muestra su área y circunferencia."""

#Importamos el módulo math para poder usar la constante pi y realizar cálculos matemáticos.
import math

#Usamos la palabra clave class para definir una nueva clase llamada Circulo.
class Circulo:
    
#Método __init__() (constructor):
#Este método especial se llama automáticamente cuando se crea una nueva instancia de la clase.
#Toma el argumento radio y lo asigna al atributo self.radio.
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        area = math.pi * self.radio ** 2
        return area

    def calcular_circunferencia(self):
        circunferencia = 2 * math.pi * self.radio
        return circunferencia

# Crear una instancia de la clase Círculo
mi_circulo = Circulo(5)

# Calcular y mostrar el área
area_circulo = mi_circulo.calcular_area()
print(f"El área del círculo es: {area_circulo}")

# Calcular y mostrar la circunferencia
circunferencia_circulo = mi_circulo.calcular_circunferencia()
print(f"La circunferencia del círculo es: {circunferencia_circulo}")