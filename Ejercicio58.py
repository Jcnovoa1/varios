"""5. Clase Persona

Crea una clase llamada Persona que tenga atributos nombre, edad y profesion.
Añade un método llamado presentarse() que muestre un mensaje de presentación con la información de la persona.
Crea instancias de la clase Persona con diferentes nombres, edades y profesiones, y haz que se presenten."""

class Persona:
    def __init__(self, nombre, edad, profesion):
        self.nombre = nombre
        self.edad = edad
        self.profesion = profesion
        
    def presentarse (self):
        print(f"Tu nombre es {self.nombre}, tu edad {self.edad} y tu profesion es {self.profesion}")
        

Personas = [ Persona("Carlos Rodriguez", "70 años", "Cerrajero"),
             Persona("Pedro Gomez", "41 años", "Ferretero"),
             Persona("Judio Esteban", "3 años", "Astronauta"),
             Persona("PamPam Rodriguez", "1322 años", "Jebus")]

for persona in Personas:
    info_personas = Persona.presentarse()
    print(info_personas)
        
    