"""Uso de Clases y Objetos  Ejercicio 1

Crear una clase llamada Persona.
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
       self.__nombre = nombre
       self.__edad = edad
       self.__dni = dni

    def mostrar_edad(self):
        print(self.__edad)
    
    def es_mayor_edad(self):
        if self.__edad >= 18:
            print ("true")
        else: print ("false")
    
persona1 = Persona("Carlos", 18, 38478434)
persona2 = Persona("Pedro", 4, 35475434)
persona3 = Persona("Julio", 45, 33434094)

persona1.mostrar_edad()
persona1.es_mayor_edad()
persona2.mostrar_edad()
persona2.es_mayor_edad()
persona3.mostrar_edad()
persona3.es_mayor_edad()
print("Fin ejercicio 1")

"""Uso de Clases y Objetos – Ejercicio 2

Crear una clase llamada ListaDeTareas con los siguientes atributos y métodos:
 Atributo de instancia privado “lista_tareas” de tipo list.
 Método de instancia público “agregarTarea(tarea)”, que recibe como argumento
una tarea que debe ser agregada a la lista de tareas (atributo “lista_tareas”) y
retorna el string “Tarea agregada correctamente a la lista” ó “La tarea no fue
agregada a la lista” en caso que la tarea se haya agregado o no a la lista
respectivamente.
 Método de instancia público “quitarTarea(tarea)”, que recibe como argumento una
tarea que debe ser eliminada de la lista de tareas (atributo “lista_tareas”) y retorna
el string “Tarea eliminada correctamente de la lista” ó “La tarea no fue eliminada de
la lista” en caso que la tarea se haya eliminado o no de la lista respectivamente.
 Método de instancia público “mostrarTareas()”, que no recibe ningún argumento y
retorna la lista de tareas (atributo “lista_tareas”) .
Luego, se debe crear una instancia de ListaDeTareas, agregar tareas a la lista, eliminar
tareas de la lista y finalmente imprimir la lista completa de tareas.
Nota: el método “quitarTarea(tarea)” debe validar si la tarea a eliminar existe en la lista
antes de ser eliminada."""

class ListaDeTareas:
    def __init__(self):
        self.lista_tareas = []
        
    def agregarTarea(self,tarea):
        if tarea not in self.lista_tareas:
            self.lista_tareas.append(tarea)
            print(f"Tarea -{tarea}- agregada correctamente a la lista")
        else: print(f"La tarea -{tarea}- no fue eliminada de la lista")
    
    def quitarTarea(self,tarea):
        if tarea in self.lista_tareas:
            self.lista_tareas.remove(tarea)
        else: print("Tarea eliminada correctamente de la lista")
        
    def mostrarTareas(self):
        return self.lista_tareas
    
mi_lista = ListaDeTareas()
    
mi_lista.agregarTarea("comer")
mi_lista.agregarTarea("comer")
mi_lista.agregarTarea("comer")
mi_lista.agregarTarea("jugar")

print(mi_lista)
print("Fin ejercicio 2")

"""Ejercicio POO con encapsulamiento y uso de atributos de instancia y de clase
Crear una clase llamada Password con las siguientes condiciones:
• Dos atributos de clase privados:
1. LONGITUD. Cuyo valor sea 8 (numérico).
2. CARACTERES_VALIDOS. Cuyo valor sea
"0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ<=>@#%
&+" (string)
• Dos atributos de instancia privados:
1. longitud. Por defecto, será igual al valor del atributo de clase LONGITUD. Y su valor no
podrá ser inferior a 6 caracteres ni mayor a 15 caracteres.
2. contraseña. Su valor aleatorio deberá ser asignado en el método generarPassword().
• Un método inicializador de instancias, con el parámetro longitud cuyo valor se asignará al
atributo de instancia. Generará una contraseña aleatoria con esa longitud invocando al
método generarPassword().
• Dos métodos de instancia públicos, cuya implementación deberá ser:
1. esFuerte(): devuelve un booleano si es fuerte o no. Para que sea fuerte debe tener
más de 1 mayúscula, 1 carácter especial, más de 1 minúscula y más de 1 números.
2. generarPassword(): genera la contraseña del objeto cuyo valor de tipo string tendrá
una longitud igual al valor del atributo de instancia “longitud”. Para la generación de la
clave puede usar los métodos random.choice() y string.join() de Python.
• Incluir métodos públicos que permitan obtener y asignar valores (getters y setters) a los
atributos de instancia privados.
• Sobreescribir el método de instancia __str__(), para que retorne la clave generada y el
valor booleano que devuelve el método “es_fuerte()”.
Luego, agregar sentencias de código Python que permitan:
• Crear una lista de objetos de tipo Password.
• Crear instancias de Password y agregarlas a la lista. Para cada objeto, se debe ingresar la
longitud de la clave por teclado. Si el valor ingresado es cero, no se pasará ningún valor
como argumento al método inicializador.
• Mostrar cada una de las contraseñas creadas y si es o no fuerte (usar un bucle). Para ello,
usar este simple formato:
contraseña1 - valor_booleano1
contraseña2 - valor_bololeano2"""

class Password:
    def __init__(self,longitud,contraseña)
       self.longitud = LONGITUD
       self.contraseña = generarPassword()
       LONGITUD = 8
       CARACTERES_VALIDOS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ<=>@#%&+"
       
    def esFuerte():
        password = generarPassword()
        if password.isupper():
            return True
    
    def generarPassword()
