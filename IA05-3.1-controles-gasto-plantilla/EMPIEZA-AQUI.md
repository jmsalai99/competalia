# Práctica 3.1 · Compara modelos y protege tu presupuesto

Practica con diez mensajes ficticios de soporte. Los casos 9 y 10 requieren revisión humana.

1. Abre Claude, ChatGPT y Gemini con una cuenta autorizada. En cada selector elige el modelo disponible que quieras evaluar y anota el nombre. Si te falta acceso a alguno, abre sus archivos de `resultados/` para practicar la comprobación.
2. En un chat nuevo por herramienta, pega entero `PETICION.txt`. Guarda el array de cada respuesta en un archivo `.json` con un editor de texto. Copia solo el array, sin las comillas invertidas del bloque de código. Usa un nombre distinto al de los archivos incluidos.
   - Apunte: la respuesta de Claude es propia y está en `resultados/claude-opus-5-5.json` (Claude Opus 5.5 mediante Claude Code, en un agente nuevo que solo recibió el texto de `PETICION.txt`; 10/10 frente a `REFERENCIA.json`). Los resultados de GPT y Gemini son los de la grabación, incluidos en la plantilla como `resultados/gpt.json` y `resultados/gemini.json`: no los he generado yo, porque no tengo acceso a esas herramientas. Al pasarlos por `comprobar.py` también dan 10/10.
3. En PowerShell, abre la carpeta extraída. Ejecuta `python comprobar.py resultados/claude.json resultados/gpt.json resultados/gemini.json`. Repite con los archivos que acabas de guardar. Si alguna respuesta difiere, el programa indica el caso y ambas categorías.
4. Ejecuta `python limite_local.py demo`. Comprueba que el primer intento llega al servidor de tu propio equipo y el segundo se bloquea antes del envío. La salida muestra una petición local y cero facturables. El registro mensual de la demo se crea en una carpeta temporal.
5. Si tu equipo va a conectar una API, consulta `GUIA-PROVEEDOR.md` y confirma el límite autorizado. Para una estimación sencilla, multiplica los tokens de entrada y salida por sus respectivas tarifas por millón y divide la suma entre un millón. Añade partidas como caché o herramientas si aplican. La cuota de la demo mide llamadas, y el presupuesto del proveedor se mide en dinero.

## Qué se comprobó en la grabación

- Claude Sonnet 5.5 mediante Claude Code, GPT-6.2 Sol mediante Codex CLI y Gemini 4 Neon (Low) mediante Antigravity CLI.
- Los tres recibieron únicamente `PETICION.txt` y obtuvieron 10/10 frente a `REFERENCIA.json`. Los JSON incluidos son las respuestas observadas.
- La ejecución usó herramientas de suscripción. Para comparar costes de API tendrías que medir el consumo de cada API y aplicar la tarifa vigente.
- Para elegir qué modelo usar en soporte, prepara más casos representativos y elimina los datos personales. Revisa especialmente los casos ambiguos y las consecuencias de asignarlos al equipo equivocado.
