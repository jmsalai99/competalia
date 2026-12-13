# IA05 · 3.1 · Recupera una consulta sin completar datos por intuición

Haz dos intentos con un servicio de prueba fuera de línea. La consulta queda guardada y no se tramita ninguna recogida.

1. Descarga el ZIP, haz clic derecho y elige **Extraer todo**. Abre la carpeta. Escribe `powershell` en la barra de direcciones del Explorador y pulsa Intro. Necesitas Python 3.11 o posterior.
2. Ejecuta `python practica.py fallo` para reproducir el caso. El error que ves forma parte del ejercicio.
3. Si quieres repetir la comparación, abre `PETICION.txt` y copia su contenido en un chat nuevo de Claude, GPT y Gemini. Guarda únicamente el objeto JSON de cada respuesta como `claude.json`, `gpt.json` o `gemini.json`, en una copia de la carpeta. Los archivos que trae el ZIP son salidas de Claude Code, Codex CLI y Antigravity CLI obtenidas con la misma petición y datos ficticios.
4. Prueba los comandos de comprobación. Puedes usar directamente las respuestas incluidas si no tienes las tres cuentas.

- `python practica.py fallo`. Prueba dos intentos locales fallidos. Debe salir con código 2. Abre incidencia-pendiente.json para comprobar la consulta guardada, los dos intentos y el estado pendiente.
- `python practica.py modelos`. Verifica el canal respaldado, la hora sin evidencia y el bloqueo al quedar solo la ficha archivada.
- `python practica.py verificar`. Contrasta las dos versiones de la ficha y conserva el dato vigente.

Para aplicar el procedimiento en tu equipo, guarda la petición, las fuentes autorizadas, el resultado y la decisión. Prueba un caso sin evidencia antes de utilizarlo en un proceso real.
