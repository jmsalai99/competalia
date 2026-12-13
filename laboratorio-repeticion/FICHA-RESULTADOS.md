# Registro de la práctica 3.1

El clasificador exige exactamente los 20 identificadores de clasificador.csv y una de cuatro categorías por caso. ESQUEMA.json expresa ese mismo contrato. El comando de verificación del ZIP aplica estas reglas desde Python. Puedes usar el esquema en otro validador para comprobar tus respuestas.

1. Ejecuta python practica.py fallo. La etiqueta «urgente» queda rechazada porque no pertenece a las cuatro categorías.
2. Ejecuta python practica.py verificar. Anota los aciertos sobre 20 y el resultado de C13 para cada respuesta archivada. Formato válido y categoría acertada son dos comprobaciones distintas.
3. En C13 se mezclan una incidencia y una factura. Si una respuesta elige una sola, anota la diferencia y conserva la revisión humana. Repite con una copia de tus propios casos ficticios.

| Respuesta | Aciertos sobre 20 | Categoría de C13 | Casos que revisar |
| --- | --- | --- | --- |
| Claude | 19 | revisión | C09: respondió `revisión`, esperado `pedido` |
| GPT | 20 | revisión | Ninguno (respuesta incluida en el ZIP, no repetida) |
| Gemini | 20 | revisión | Ninguno (respuesta incluida en el ZIP, no repetida) |

Anota qué evidencia te hizo aceptar el resultado y qué revisarías antes de aplicarlo en tu trabajo.

## Evidencia conservada (13-12-2026)

- Datos: los veinte mensajes de `clasificador.csv` son ficticios; no contienen nombres, correos, teléfonos ni identificadores reales.
- Claude: respuesta nueva de Claude Sonnet 5.5 a `PETICION.txt` sin modificar. La respuesta tal como llegó está en `evidencia/claude-respuesta-original.txt`; `claude.json` contiene solo el objeto JSON.
- GPT y Gemini: no se repitieron por falta de acceso a esas herramientas. `gpt.json` y `gemini.json` son los incluidos en el ZIP.
- Comprobaciones: la salida de `python practica.py fallo` y `python practica.py verificar` está en `evidencia/salida-comprobaciones.txt`.
- Segundo validador: `validar_esquema.py` aplica `ESQUEMA.json` con la biblioteca jsonschema y da el mismo resultado que `practica.py verificar`.
- Formato: las tres respuestas pasan el esquema (20 identificadores, cuatro categorías). Acierto: Claude falla C09.
- C09 («¿Podéis indicar el estado del pedido?»): el mensaje no trae número de pedido y la petición pide `revisión` si faltan datos, así que las dos lecturas son defendibles. Pendiente de decisión humana: aclarar la regla en la petición o aceptar `revisión` como válida.
- C13: los tres modelos lo dejan en `revisión`; se mantiene la revisión humana.

## Prueba con Claude Opus 5.5 (13-12-2026)

- Misma `PETICION.txt`, tres intentos independientes: 20/20 en los tres, formato válido y C13 en `revisión`.
- C09, el caso que falló Claude Sonnet 5.5 en su único intento, sale `pedido` las tres veces.
- Respuestas tal como llegaron en `evidencia/opus-5.5-intento-1.txt` a `-3.txt`; los `.json` contienen solo el objeto. `claude.json` sigue siendo la respuesta de Sonnet 5.5.
- Límite: Sonnet tiene un intento y Opus tres, sobre veinte casos. No basta para afirmar que un modelo sea mejor que el otro.
