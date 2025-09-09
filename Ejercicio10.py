""""Ejercicio POO con encapsulamiento y uso de atributos de instancia y de clase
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
    # Atributos de clase privados
    __LONGITUD = 8
    __CARACTERES_VALIDOS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ<=>@#%&+"

    def __init__(self, longitud=__LONGITUD):
        if longitud < 6 or longitud > 15:
            raise ValueError("La longitud debe estar entre 6 y 15 caracteres.")
        self.__longitud = longitud
        self.__contraseña = self.generarPassword()

    def generarPassword(self):
        return ''.join(random.choice(self.__CARACTERES_VALIDOS) for _ in range(self.__longitud))

    def esFuerte(self):
        mayusculas = sum(1 for c in self.__contraseña if c.isupper())
        minusculas = sum(1 for c in self.__contraseña if c.islower())
        digitos = sum(1 for c in self.__contraseña if c.isdigit())
        especiales = sum(1 for c in self.__contraseña if c in "!@#$%^&*()-_=+<>?")
        return mayusculas > 1 and minusculas > 1 and digitos > 1 and especiales > 0

    def get_longitud(self):
        return self.__longitud

    def get_contraseña(self):
        return self.__contraseña

    def __str__(self):
        return f"{self.__contraseña} - {'Fuerte' if self.esFuerte() else 'No fuerte'}"

# Crear una lista de objetos Password
passwords = []

# Crear instancias de Password y agregarlas a la lista
while True:
    try:
        longitud = int(input("Ingrese la longitud de la contraseña (0 para salir): "))
        if longitud == 0:
            break
        password = Password(longitud)
        passwords.append(password)
    except ValueError as e:
        print(e)

# Mostrar contraseñas y si son fuertes
for pwd in passwords:
    print(pwd)