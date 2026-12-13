# IA05 · 3.2 · Responde con documentos y comprueba la cita

Ayudas a soporte a responder con el manual correcto. El objetivo es que un modelo redacte con contexto recuperado de documentos ficticios, que cada respuesta cite su pasaje y que se quede sin responder si falta una fuente autorizada.

## Empieza aquí

1. Extrae el ZIP en una carpeta nueva. En Windows, abre esa carpeta en el Explorador, haz clic en la barra de direcciones, escribe `powershell` y pulsa Enter. Necesitas Python 3.11 o posterior. Compruébalo con `python --version`; si tu instalación usa el lanzador de Windows, sustituye `python` por `py`.
2. Ejecuta `python practica.py inicial`. El fallo está preparado para que lo reproduzcas. La búsqueda confunde el modelo BR-4 con BR-40 y devuelve 30 días. Abre `02-br-4-filtro.md`: el manual correcto indica 90 días.
3. Ejecuta `python rag.py preparar`. Usa `criterio-revisado.json` para exigir el modelo exacto y el permiso adecuado. Abre `PETICION.txt`. Al final verás las preguntas y el contexto autorizado que se enviará. `contexto.json` también lo presenta por separado. La petición se forma con las preguntas y los pasajes recuperados. No copia los resultados de la tabla de comprobación. Para ver dos ejemplos, ejecuta `python rag.py fuentes`.
4. Empieza un chat nuevo en Claude, ChatGPT y Gemini. Pega **todo** `PETICION.txt` en los tres. Guarda cada respuesta en la carpeta como `mi-claude.json`, `mi-gpt.json` y `mi-gemini.json`. Copia solo el array JSON, desde el corchete de apertura hasta el de cierre, sin añadir texto ni marcas del bloque de código. Si no tienes una de las cuentas, puedes comprobar sus respuestas grabadas en los archivos `32-*.json`.
5. Ejecuta `python rag.py verificar 32-claude.json 32-gpt.json 32-gemini.json` y repite con tus tres archivos. En la grabación aparecen cinco citas exactas y cinco abstenciones correctas por modelo. El comando coteja el archivo, la sección y el pasaje, y detecta si una respuesta sin evidencia hizo una afirmación. Revisa tú también si la redacción está respaldada: abre `02-br-4-filtro.md` y compara la cifra. Para destacar los casos BR-4 y BR-99 de las respuestas grabadas, ejecuta `python rag.py respuestas 32-claude.json 32-gpt.json 32-gemini.json`.
6. En tu trabajo, repite primero con documentos ficticios o autorizados. Introduce una pregunta nueva con evidencia y otra sin evidencia. Si adaptas `consultas.csv`, actualiza la instrucción y vuelve a preparar la petición. El CSV indica quién tiene permiso para leer cada fuente en este laboratorio. Una aplicación de empresa debe usar el permiso de una cuenta autenticada antes de entregar un pasaje al asistente.

## Qué se grabó

Se usaron Claude Sonnet 5.5 en Claude Code, GPT-6.2 Sol en Codex CLI y Gemini 4 Neon (Low) en Antigravity CLI, con la misma petición y fuentes ficticias. Los tres archivos JSON incluidos conservan sus respuestas observadas. Para repetir la comprobación de los archivos incluidos basta con Python, sin acceder a una API.