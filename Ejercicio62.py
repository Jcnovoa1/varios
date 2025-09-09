"""Clase "Rectángulo" con optimización:
Crea una clase Rectangulo con atributos ancho y alto.
Implementa métodos para calcular el área y el perímetro.
Asegúrate de que los atributos sean privados y usa métodos "getter" y "setter" para acceder a ellos."""

class Rectangulo:
    def __init__(self, ancho,alto):
        self.__ancho = ancho
        self.__alto = alto
        
    def get_ancho(self):
        return self.__ancho
    def set_ancho(self, ancho):
        self.__ancho = ancho
        return ancho
    
    def get_alto(self):
        return self.__alto
    def set_alto(self, alto):
        self.__alto = alto
        return self.__alto
        
    def calcular_area (self):
        return self.__alto * self.__ancho
    def calcular_perimetro(self):
        return 2 * (self.__alto + self.__ancho)
    
Mi_rectangulo = Rectangulo(4,5)
area = Mi_rectangulo.calcular_area()
perimetro = Mi_rectangulo.calcular_perimetro()
    
print(f"Área del rectángulo: {area}")
print(f"Perímetro del rectángulo: {perimetro}")
    
        
    