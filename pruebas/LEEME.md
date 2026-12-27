# Pruebas de Kairós

Desde la carpeta del repositorio, antes de publicar:

- `python3 pruebas/volver.py`: todas las flechas de atrás.
- `python3 pruebas/azar8.py 1`: recorre al azar todos los ejercicios y el diario. "largo" no es un fallo.
- `python3 pruebas/avisos.py`: avisos, con un servidor simulado.
- `python3 pruebas/dia.py`: el Diario aprovecha los ejercicios del día.
- `python3 pruebas/reto.py`: Reto, Alba, Freno, Chequeo y respuestas múltiples.
- `python3 pruebas/basicos.py`: la tarjeta de básicos en Inicio.
- `python3 pruebas/nuevo.py`: Arranque, semana, conversaciones pendientes, Claude simulado y Todos.

Todas deben acabar con `errores []` y `consola []`. Los datos son de ejemplo.

Al publicar: cambiar la versión en `index.html` (dos sitios) y en `sw.js`.
- `clave.py`: clave de Claude en el móvil (simulada) y diagnóstico para copiar.
- `siete.py`: seguimiento, niveles, conversación difícil, Alba por niveles y objetivo del mes.
- `ia.py`: inteligencia por dentro, con respuestas simuladas, fallos y riesgo.
- `recarga.py`: botón de recargar con una versión nueva de verdad.
- `coherencia.py 60 [ia]`: recorre todos los ejercicios respuesta a respuesta y busca repetidos, contradicciones y pantallas sin salida.
- `cuento.py`: lo que cuento con mis palabras viaja al ejercicio.
- `objetivos.py`: la lista de objetivos del año, plegada en Inicio.
