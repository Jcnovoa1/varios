// Selecciona el formulario y el elemento donde se mostrará el resultado
const form = document.getElementById('calculadora-form');
const resultadoElement = document.getElementById('resultado');

// Escucha el evento de envío del formulario
form.addEventListener('submit', async (event) => {
    event.preventDefault(); // Previene el comportamiento por defecto de recargar la página

    // Crea un objeto FormData con los datos del formulario
    const formData = new FormData(form);

    try {
        // Envía una petición POST al servidor de Flask
        const response = await fetch(form.action, {
            method: 'POST',
            body: formData
        });

        // Verifica si la respuesta es exitosa (código 200)
        if (!response.ok) {
            throw new Error('Error al conectar con el servidor.');
        }

        // Obtiene el resultado como texto de la respuesta del servidor
        const resultado = await response.text();
        
        // Muestra el resultado en la página
        resultadoElement.textContent = resultado;

    } catch (error) {
        console.error('Error:', error);
        resultadoElement.textContent = 'Error: No se pudo calcular.';
    }
});