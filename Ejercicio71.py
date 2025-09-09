"""¡Excelente idea! Practicar es la mejor manera de entender la POO. Aquí tienes algunos ejercicios básicos que puedes implementar en Python para practicar los conceptos que mencionamos:

Ejercicio 1: La Clase Coche

Crea una clase llamada Coche.
Define un método __init__ que tome como argumentos el modelo, el color y la velocidad_maxima. Inicializa los atributos de instancia correspondientes.
Define un método acelerar que tome un valor de incremento_velocidad y aumente una variable interna velocidad_actual (inicializada en 0). Imprime un mensaje indicando la nueva velocidad.
Define un método frenar que tome un valor de decremento_velocidad y disminuya la velocidad_actual. Asegúrate de que la velocidad no sea menor que 0. Imprime un mensaje indicando la nueva velocidad.
Crea al menos dos objetos Coche con diferentes modelos y colores.
Llama a los métodos acelerar y frenar en estos objetos para ver cómo cambian sus velocidades.

Ejercicio 2: La Clase CuentaBancaria

Crea una clase llamada CuentaBancaria.
Define un método __init__ que tome como argumento el titular y el saldo_inicial (con un valor predeterminado de 0). Inicializa los atributos de instancia correspondientes (titular y saldo).
Define un método depositar que tome una cantidad y la añada al saldo. Imprime un mensaje indicando el depósito y el nuevo saldo.
Define un método retirar que tome una cantidad y la reste del saldo. Asegúrate de que haya suficiente saldo antes de realizar el retiro. Imprime un mensaje indicando el retiro y el nuevo saldo (o un mensaje de error si no hay suficiente saldo).
Crea al menos dos objetos CuentaBancaria con diferentes titulares y saldos iniciales.
Realiza algunas operaciones de depósito y retiro en estas cuentas.

Ejercicio 3: Herencia - Clase Animal y sus Subclases

Crea una clase base llamada Animal con un método emitir_sonido que imprima un sonido genérico ("Sonido de animal"). También puede tener un atributo nombre inicializado en el __init__.
Crea dos subclases de Animal: Perro y Gato.
Sobrescribe el método emitir_sonido en cada subclase para que imprima el sonido característico de cada animal ("¡Guau!" para Perro y "¡Miau!" para Gato).
Crea instancias de Animal, Perro y Gato.
Llama al método emitir_sonido en cada una de las instancias para observar el polimorfismo.

Ejercicio 4: Encapsulamiento (con convención)

Modifica la clase Coche del Ejercicio 1.
Haz que el atributo velocidad_actual sea "privado" utilizando la convención del doble guion bajo (__velocidad_actual).
Intenta acceder a __velocidad_actual directamente desde fuera de los objetos Coche. Observa el error que se genera.
Crea métodos obtener_velocidad y establecer_velocidad (getters y setters) para acceder y modificar la __velocidad_actual de forma controlada.

Consejos para empezar:

Comienza con el Ejercicio 1 y avanza gradualmente.
Para cada ejercicio, piensa en qué atributos necesita tu clase para almacenar datos y qué métodos necesita para realizar acciones.
Crea instancias de tus clases y prueba sus métodos para asegurarte de que funcionan como esperas.
No dudes en experimentar y modificar los ejercicios para entender mejor los conceptos.
¡Espero que estos ejercicios te sean útiles para practicar la POO en Python! Si tienes alguna pregunta mientras los implementas, no dudes en consultarme. ¡Mucha suerte!"""