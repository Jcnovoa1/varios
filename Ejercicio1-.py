class Persona:
    def __init__(self,nombre,edad,dni):
        self.__nombre = nombre
        self.__edad = edad
        self.__dni = dni

    def mostrar_edad(self):
        return f"Mi edad es {self.__edad}"
    
    def es_mayor_edad(self):
        return self.__edad >= 18
    
    def mostrar_dni(self):
        return f"Mi dni es {self.__dni}"
    
    def mostrar_nombre(self):
        return f"Mi nombre es {self.__nombre}"
    
   
        
    
persona1 = Persona("Ana", 30, "12345678A")
print(persona1.mostrar_edad())  
print(persona1.es_mayor_edad())  
print(persona1.mostrar_dni())
print(persona1.mostrar_nombre())



     