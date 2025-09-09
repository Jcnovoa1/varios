"""Calculadora Simple: Permite al usuario realizar operaciones básicas (suma, resta, multiplicación, división).

Habilidades: Entrada/salida de usuario (input/print), funciones, manejo de errores básicos (por ejemplo, división por cero)."""

from flask import Flask, render_template, request

# Crea la instancia de la aplicación Flask
app = Flask(__name__)

# Define la ruta principal para mostrar la calculadora
@app.route('/')
def index():
    # Renderiza la plantilla HTML
    return render_template('index.html')

# Define la ruta para procesar las operaciones
# 'methods' indica que esta ruta acepta peticiones POST
@app.route('/calcular', methods=['POST'])
def calcular():
    # Obtiene los datos enviados desde el formulario HTML
    try:
        num1 = float(request.form['numero1'])
        num2 = float(request.form['numero2'])
        operacion = request.form['operacion']
        resultado = 0

        # Lógica de la calculadora (la misma que ya tenías)
        if operacion == 'suma':
            resultado = num1 + num2
        elif operacion == 'resta':
            resultado = num1 - num2
        elif operacion == 'multiplicacion':
            resultado = num1 * num2
        elif operacion == 'division':
            # Manejo de error si se divide por cero
            if num2 != 0:
                resultado = num1 / num2
            else:
                return "Error: No se puede dividir por cero."
        
        # Devuelve el resultado como una cadena de texto
        return str(resultado)
        
    except (ValueError, KeyError):
        return "Error: Datos inválidos."

# Inicia el servidor
if __name__ == '__main__':
    app.run(debug=True)