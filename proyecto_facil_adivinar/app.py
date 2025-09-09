"""Nivel Fácil (Para construir una base sólida)
Estos proyectos son ideales para familiarizarte con la sintaxis básica de Python, la lógica de programación y el manejo de datos.

Juego de Adivinar el Número: Un clásico. El programa elige un número aleatorio y el usuario debe adivinarlo. Incluye pistas (mayor o menor).

Habilidades: Variables, tipos de datos, condicionales (if/else), bucles (while), generación de números aleatorios (random)."""

import random # Importa el módulo 'random' para generar números aleatorios, que se usará para el número secreto del juego.
from flask import Flask, render_template, request, session, redirect, url_for # Importa las clases y funciones necesarias de Flask.
# Flask: La clase principal para crear la aplicación web.
# render_template: Función para cargar y renderizar archivos HTML (plantillas).
# request: Objeto que contiene los datos de la solicitud HTTP enviada por el navegador (ej. datos de formulario).
# session: Un diccionario para almacenar datos específicos del usuario entre diferentes solicitudes HTTP, crucial para mantener el estado del juego.
# redirect: Función para redirigir al navegador a una URL diferente.
# url_for: Función para construir URLs para funciones de la aplicación o archivos estáticos.
import os # Importa el módulo 'os' para interactuar con el sistema operativo. Aunque no se usa directamente para rutas de archivos en esta configuración, es una importación común en proyectos web.

# --- Configuración de la Aplicación Flask ---

# Inicializa la aplicación Flask.
# El primer argumento, __name__, ayuda a Flask a saber dónde buscar recursos.
# template_folder='.': Configura la ubicación de las plantillas HTML. El '.' indica que Flask debe buscar
#                      los archivos HTML (como 'index.html') en el directorio actual (la misma carpeta donde está 'app.py').
# static_folder='.': Configura la ubicación de los archivos estáticos (como 'style.css', JavaScript, imágenes).
#                    El '.' indica que Flask debe buscar estos archivos también en el directorio actual.
app = Flask(__name__, template_folder='.', static_folder='.')

# Configura una clave secreta para la sesión de Flask.
# Esta clave es esencial para la seguridad de las sesiones, ya que Flask la usa para firmar criptográficamente
# los datos de la sesión, evitando que sean manipulados por el cliente.
# ¡IMPORTANTE! En una aplicación real, esta clave debe ser una cadena muy larga, aleatoria y compleja,
# y nunca debe estar directamente en el código fuente (por ejemplo, se cargaría desde una variable de entorno).
app.secret_key = 'tu_clave_secreta_muy_segura_y_larga_para_tu_aplicacion_unica_aqui'

# --- Rutas de la Aplicación (Endpoints) ---

# Define la ruta principal de la aplicación.
# '@app.route('/')' asocia la función 'index' con la URL raíz del sitio (ej. http://127.0.0.1:5000/).
# methods=['GET', 'POST'] especifica que esta ruta puede manejar dos tipos de solicitudes HTTP:
# - GET: Cuando el navegador solicita la página por primera vez o se recarga (ej. al escribir la URL).
# - POST: Cuando el usuario envía datos a través de un formulario HTML.
@app.route('/', methods=['GET', 'POST'])
def index():
    # Lógica para inicializar o reiniciar el juego.
    # Este bloque se ejecuta si:
    # 1. 'numero_secreto' no existe en la sesión (lo que ocurre la primera vez que un usuario visita la página).
    # O
    # 2. La solicitud es de tipo GET Y el navegador envió un parámetro 'reset' en la URL (ej. http://127.0.0.1:5000/?reset=true).
    if 'numero_secreto' not in session or (request.method == 'GET' and 'reset' in request.args):
        session['numero_secreto'] = random.randint(1, 100) # Genera un nuevo número entero aleatorio entre 1 y 100 y lo guarda en la sesión.
        session['intentos'] = 0 # Inicializa el contador de intentos a cero en la sesión.
        session['mensaje'] = "Estoy pensando en un número entre 1 y 100. ¡Adivina!" # Establece el mensaje inicial del juego.
        session['juego_terminado'] = False # Establece la bandera de juego terminado en False.

    # Lógica para procesar la adivinanza del usuario.
    # Este bloque se ejecuta si:
    # 1. La solicitud es de tipo POST (lo que ocurre cuando el usuario envía el formulario de adivinanza).
    # Y
    # 2. El juego aún no ha terminado (session.get('juego_terminado') es False o None).
    if request.method == 'POST' and not session.get('juego_terminado'):
        try:
            # Intenta obtener el valor del campo 'adivinanza' del formulario enviado por POST.
            # request.form es un diccionario que contiene los datos del formulario.
            # int() intenta convertir la cadena de texto a un número entero.
            intento_usuario = int(request.form['adivinanza'])
            session['intentos'] += 1 # Incrementa el contador de intentos en la sesión.

            numero_secreto = session['numero_secreto'] # Recupera el número secreto de la sesión.
            intentos = session['intentos'] # Recupera el número actual de intentos de la sesión.

            # Compara la adivinanza del usuario con el número secreto y actualiza el mensaje en la sesión.
            if intento_usuario < numero_secreto:
                session['mensaje'] = "¡Demasiado bajo! Intenta de nuevo."
            elif intento_usuario > numero_secreto:
                session['mensaje'] = "¡Demasiado alto! Intenta de nuevo."
            else:
                # Si el usuario adivina el número correctamente.
                session['mensaje'] = f"¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intentos."
                session['juego_terminado'] = True # Marca el juego como terminado en la sesión.
        except ValueError:
            # Captura un error si el usuario introduce algo que no puede convertirse a número entero.
            session['mensaje'] = "Entrada inválida. Por favor, introduce un número entero."
        except Exception as e:
            # Captura cualquier otro tipo de error inesperado que pueda ocurrir durante el procesamiento.
            session['mensaje'] = f"Ocurrió un error inesperado: {e}"
            session['juego_terminado'] = True # En caso de un error grave, el juego también se marca como terminado.

    # Renderiza la plantilla HTML 'index.html'.
    # Se le pasan las variables 'mensaje', 'intentos' y 'juego_terminado' desde la sesión.
    # Estas variables estarán disponibles en 'index.html' a través del motor de plantillas Jinja2 (ej. {{ mensaje }}).
    return render_template('index.html',
                           mensaje=session['mensaje'],
                           intentos=session['intentos'],
                           juego_terminado=session['juego_terminado'])

# Define una ruta separada para manejar la acción de reiniciar el juego.
# '@app.route('/reiniciar')' asocia la función 'reiniciar' con la URL '/reiniciar'.
@app.route('/reiniciar')
def reiniciar():
    # Redirige al navegador del usuario a la URL de la función 'index'.
    # url_for('index', reset='true') genera la URL para la ruta 'index' y le añade el parámetro 'reset=true'.
    # Esto activará la lógica de inicialización del juego en la función 'index()' cuando el navegador sea redirigido.
    return redirect(url_for('index', reset='true'))

# --- Ejecución de la Aplicación ---

# Este bloque condicional asegura que el servidor de Flask solo se inicie cuando el script
# 'app.py' se ejecuta directamente (ej. al escribir 'python app.py' en la terminal),
# y no cuando es importado como un módulo por otro script.
if __name__ == '__main__':
    # Inicia el servidor de desarrollo de Flask.
    # debug=True:
    # - Habilita el recargado automático del servidor cuando se detectan cambios en el código fuente.
    # - Proporciona un depurador interactivo en el navegador para ayudar a identificar y solucionar errores.
    # ¡IMPORTANTE!: NUNCA uses debug=True en un entorno de producción, ya que expone información sensible
    # y puede ser un riesgo de seguridad.
    app.run(debug=True)
