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

import random

class Password:
    __LONGITUD = 8 
    __CARACTERES_VALIDOS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ<=>@#%&+" 

    def __init__(self, longitud=None):
        if longitud is None:
            self.__longitud = Password.__LONGITUD
        else:
            if 6 <= longitud <= 15:
                self.__longitud = longitud
            else:
                print(f"Advertencia: La longitud debe estar entre 6 y 15. Se usará la longitud por defecto ({Password.__LONGITUD}).")
                self.__longitud = Password.__LONGITUD
        
        self.__contraseña = self.generarPassword()

    def generarPassword(self):
        """
        Genera una nueva contraseña aleatoria para este objeto.
        La longitud será igual al atributo de instancia 'longitud'.
        """
        
        return ''.join(random.choice(Password.__CARACTERES_VALIDOS) for _ in range(self.__longitud))

    def esFuerte(self):
        """
        Verifica si la contraseña es "fuerte" según los criterios:
        Más de 1 mayúscula, más de 1 minúscula, más de 1 número, y al menos 1 carácter especial.
        """
        mayusculas = 0
        minusculas = 0
        numeros = 0
        especiales = 0
        
        caracteres_especiales_validos = "<=>@#%&+"

        for char in self.__contraseña:
            if 'A' <= char <= 'Z': 
                mayusculas += 1
            elif 'a' <= char <= 'z':
                minusculas += 1
            elif '0' <= char <= '9': 
                numeros += 1
            elif char in caracteres_especiales_validos: 
                especiales += 1
        
        return mayusculas > 1 and minusculas > 1 and numeros > 1 and especiales >= 1

    def get_longitud(self):
        """Retorna la longitud de la contraseña."""
        return self.__longitud

    def get_contraseña(self):
        """Retorna la cadena de la contraseña generada."""
        return self.__contraseña

    def set_longitud(self, nueva_longitud):
        """
        Asigna una nueva longitud a la contraseña, validando el rango.
        Si la longitud es válida, la contraseña se regenera.
        """
        if 6 <= nueva_longitud <= 15:
            self.__longitud = nueva_longitud
            self.__contraseña = self.generarPassword()
        else:
            print("Error: La longitud debe estar entre 6 y 15 caracteres para poder cambiarla.")

    def __str__(self):
        """
        Define cómo se representa el objeto Password cuando se imprime.
        Muestra la contraseña generada y si es fuerte.
        """
        return f"{self.__contraseña} - {self.esFuerte()}"

if __name__ == "__main__":
    lista_de_passwords = [] 

    print("--- Generador de Contraseñas ---")
    print("Ingresa la longitud deseada para cada contraseña (entre 6 y 15).")
    print("Si ingresas '0', se usará la longitud por defecto (8).")
    print("Escribe 'salir' para terminar el programa.")

    while True:
        try:
            input_usuario = input("\nLongitud de la contraseña a generar: ")
            
            if input_usuario.lower() == 'salir':
                break 
            
            longitud_ingresada = int(input_usuario) 
            
            if longitud_ingresada == 0:
                password_obj = Password() 
            else:
                password_obj = Password(longitud_ingresada) 
            
            lista_de_passwords.append(password_obj) 
            
        except ValueError:
            print("¡Entrada inválida! Por favor, ingresa un número o la palabra 'salir'.")

    print("\n--- Tus contraseñas generadas ---")
    for p in lista_de_passwords:
        print(p)