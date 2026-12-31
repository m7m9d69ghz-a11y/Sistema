# Pruebas de Kairós

Desde la carpeta del repositorio, antes de publicar:

- `python3 pruebas/volver.py`: todas las flechas de atrás.
- `python3 pruebas/azar8.py 1`: recorre al azar todos los ejercicios y el diario. "largo" no es un fallo.
- `python3 pruebas/avisos.py`: avisos, con un servidor simulado.
- `python3 pruebas/dia.py`: el Diario aprovecha los ejercicios del día.
- `python3 pruebas/reto.py`: Reto, Alba, Freno, Chequeo y respuestas múltiples.
- `python3 pruebas/basicos.py`: la página de básicos y las rutinas de los objetivos.
- `python3 pruebas/nuevo.py`: Arranque, semana, conversaciones pendientes, Claude simulado y Todos.

Todas deben acabar con `errores []` y `consola []`. Los datos son de ejemplo.

Al publicar: cambiar la versión en `index.html` (dos sitios) y en `sw.js`.
- `clave.py`: clave de Claude en el móvil (simulada) y diagnóstico para copiar.
- `siete.py`: seguimiento, niveles, conversación difícil, y Alba por niveles.
- `ia.py`: inteligencia por dentro, con respuestas simuladas, fallos y riesgo.
- `recarga.py`: botón de recargar con una versión nueva de verdad.
- `coherencia.py 60 [ia]`: recorre todos los ejercicios respuesta a respuesta y busca repetidos, contradicciones y pantallas sin salida.
- `cuento.py`: lo que cuento con mis palabras viaja al ejercicio.
- `objetivos.py`: la lista de objetivos del año, con resultados, proyectos e ideas.
- `cortos.py`: los 19 ejercicios cortos, tres vueltas, con el reloj acelerado.
- `rutina.py`: lo que toca a cada hora, el aviso único y el plan del día.
- `entreno.py`: el entrenamiento del día, escrito y a medida, con fallos y riesgo.
- `diag.py`: el diagnóstico recoge respuestas, cómo salgo, lo que falta y lo que digo yo.
- `largo.py`: no es una prueba; hace que las demás entren directas a la versión larga.
