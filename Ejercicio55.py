"""2. Clase Rectángulo

Crea una clase llamada Rectángulo que tenga atributos ancho y alto.
Añade un método llamado calcular_area() que calcule y devuelva el área del rectángulo (área = ancho * alto).
Añade un método llamado calcular_perímetro() que calcule y devuelva el perímetro del rectángulo (perímetro = 2 * (ancho + alto)).
Crea una instancia de la clase Rectángulo con un ancho de 4 y un alto de 6, y muestra su área y perímetro."""

class Rectangulo:
     def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        
     def calcular_area(self):
        area = self.ancho * self.alto 
        return area
    
     def calcular_perimetro(self):
        perimetro = self.ancho + self.alto + self.ancho + self.alto
        return perimetro
    
mi_rectangulo = Rectangulo(4,6)
    
area_rectangulo = mi_rectangulo.calcular_area()
print(f"El área del rectangulo es: {area_rectangulo}")

perimetro_rectangulo = mi_rectangulo.calcular_perimetro()
print(f"El área del rectangulo es: {perimetro_rectangulo}")
    