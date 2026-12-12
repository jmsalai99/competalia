# IA05 · 3.1 · Valida una respuesta y proyecta el coste

## Empieza desde cero en Windows

Descarga el ZIP y pulsa con el botón derecho sobre el archivo. Elige **Extraer todo**.
Abre la carpeta extraída. Lee este archivo con el Bloc de notas. Para abrir una terminal
en la carpeta, pulsa sobre la barra de direcciones del Explorador, escribe `powershell`
y pulsa Intro. Ejecuta `python --version`; si tu Windows reconoce `py` en su lugar,
usa `py` delante de los mismos comandos. Si aún no tienes Python, puedes obtenerlo en
[python.org](https://www.python.org/downloads/windows/). En los chats, guarda cada salida
con un nombre distinto y conserva intactos los archivos de ejemplo del ZIP.

El equipo de soporte necesita impedir que una categoría desconocida llegue al sistema y estimar el gasto antes de conectar la API de producción.

1. Ejecuta `python practica.py validar resultados/ejemplo-invalido.json`. Este ejemplo didáctico contiene «urgente», una categoría distinta de las cuatro permitidas. Debe rechazarse.
2. Ejecuta `python practica.py validar resultados/claude.json resultados/gpt.json resultados/gemini.json`. Debe aceptar los tres JSON y mostrar 10/10 en cada caso. Las respuestas incluidas proceden de ejecuciones reales de Claude Sonnet 5.5 en Claude Code, GPT‑6.2 Sol en Codex CLI y Gemini 4 Neon (Low) en Antigravity CLI.
3. Repite con tu cuenta de Claude, ChatGPT o Gemini. Pega la petición de `PETICION.txt` y guarda solo el array JSON en un archivo. Pasa ese archivo por el mismo validador. Puedes practicar con las respuestas incluidas aunque tu cuenta no tenga acceso a un modelo concreto.
4. Ejecuta `python practica.py coste USO-EJEMPLO.json`. El archivo aporta 500 tokens de entrada, 100 de salida y tarifas de ejemplo de 2 y 10 USD por millón. Con esos datos, mil llamadas iguales se proyectan en 2,00 USD. Es un supuesto editable para aprender la fórmula; el uso de las tres CLI se obtuvo con herramientas de suscripción.
5. Para completar el paso con **una API real**, solicita un proyecto o espacio de prueba autorizado. Desde el entorno seguro del proveedor, usa un modelo disponible en ese espacio y envía la misma petición. Copia únicamente la respuesta y los contadores de uso. En OpenAI y Claude busca el objeto `usage`; en Gemini busca `usageMetadata`. Introduce los tokens facturables y las tarifas vigentes del modelo en una copia de `USO-EJEMPLO.json`. Si hay caché, razonamiento facturado o herramientas, comprueba los conceptos y aplicabilidad en la factura. Puesto que la lección pide una proyección a mil llamadas, basta con medir una llamada de prueba autorizada.
6. Comprueba con la persona que controla el presupuesto qué límite o alertas ofrece el proyecto y qué comportamiento tiene al alcanzarlos. Si no tienes cuenta API, puedes completar los pasos 1–4 con el ZIP.

- [Precios de Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)
- [Precios de OpenAI](https://developers.openai.com/api/docs/pricing)
- [Precios de Gemini API](https://ai.google.dev/gemini-api/docs/pricing)
- [Tokens y uso en Gemini API](https://ai.google.dev/gemini-api/docs/tokens)
