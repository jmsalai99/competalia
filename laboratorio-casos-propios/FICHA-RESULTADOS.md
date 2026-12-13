# Registro de la práctica 3.1

El clasificador exige exactamente los 20 identificadores de clasificador.csv y una de cuatro categorías por caso. ESQUEMA.json expresa ese mismo contrato. El comando de verificación del ZIP aplica estas reglas desde Python. Puedes usar el esquema en otro validador para comprobar tus respuestas.

1. Ejecuta python practica.py fallo. La etiqueta «urgente» queda rechazada porque no pertenece a las cuatro categorías.
2. Ejecuta python practica.py verificar. Anota los aciertos sobre 20 y el resultado de C13 para cada respuesta archivada. Formato válido y categoría acertada son dos comprobaciones distintas.
3. En C13 se mezclan una incidencia y una factura. Si una respuesta elige una sola, anota la diferencia y conserva la revisión humana. Repite con una copia de tus propios casos ficticios.

| Respuesta | Aciertos sobre 20 | Categoría de C13 | Casos que revisar |
| --- | --- | --- | --- |
| Claude | 20 | revisión | Ninguno en el intento archivado; C02 en un intento anterior (ver abajo) |
| GPT | sin respuesta | sin respuesta | No se ejecutó: sin acceso a la herramienta |
| Gemini | sin respuesta | sin respuesta | No se ejecutó: sin acceso a la herramienta |

Anota qué evidencia te hizo aceptar el resultado y qué revisarías antes de aplicarlo en tu trabajo.

## Evidencia conservada (13-12-2026) · casos propios

- Datos: `clasificador.csv` contiene veinte mensajes ficticios nuevos, escritos para esta repetición. `PETICION.txt` conserva la instrucción original y lleva los mensajes nuevos.
- Claude: respuesta de Claude Sonnet 5.5 en `evidencia/claude-respuesta-original.txt`; `claude.json` es ese mismo objeto JSON.
- Dos intentos: en el primero el caso mixto estaba en C12 y Claude sacó 19/20, porque dio `revisión` a «Necesito la factura de la compra de octubre.» (C02, esperado `factura`). Moví el caso mixto a C13, que es el que muestra `practica.py fallo`, y repetí la petición: 20/20. Solo está archivada la segunda respuesta; la primera se sobrescribió.
- Validación: `practica.py verificar` no se puede ejecutar aquí porque exige los tres JSON. Las respuestas se validan con `validar_esquema.py`, que aplica `ESQUEMA.json` con la biblioteca jsonschema y cuenta aciertos. Salida en `evidencia/salida-comprobaciones.txt`.
- C13 («El pedido 801 llegó incompleto y además falta la factura.»): Claude lo deja en `revisión`; se mantiene la revisión humana.
- Antes de aplicarlo: el resultado cambia entre intentos con la misma instrucción (19/20 y 20/20), así que un único 20/20 no basta como evidencia.

## Prueba con Claude Opus 5.5 (13-12-2026)

- Misma `PETICION.txt`, tres intentos independientes: 20/20 en los tres, formato válido y C13 en `revisión`.
- C02, el caso que falló Claude Sonnet 5.5 en su primer intento, sale `factura` las tres veces.
- Respuestas tal como llegaron en `evidencia/opus-5.5-intento-1.txt` a `-3.txt`; los `.json` contienen solo el objeto. `claude.json` sigue siendo la respuesta de Sonnet 5.5.
- Límite: Sonnet tiene dos intentos y Opus tres, sobre veinte casos. No basta para afirmar que un modelo sea mejor que el otro.
