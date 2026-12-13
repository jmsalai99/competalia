# Registro de la práctica 3.1

El clasificador exige exactamente los 20 identificadores de clasificador.csv y una de cuatro categorías por caso. ESQUEMA.json expresa ese mismo contrato. El comando de verificación del ZIP aplica estas reglas desde Python. Puedes usar el esquema en otro validador para comprobar tus respuestas.

1. Ejecuta python practica.py fallo. La etiqueta «urgente» queda rechazada porque no pertenece a las cuatro categorías.
2. Ejecuta python practica.py verificar. Anota los aciertos sobre 20 y el resultado de C13 para cada respuesta archivada. Formato válido y categoría acertada son dos comprobaciones distintas.
3. En C13 se mezclan una incidencia y una factura. Si una respuesta elige una sola, anota la diferencia y conserva la revisión humana. Repite con una copia de tus propios casos ficticios.

| Respuesta | Aciertos sobre 20 | Categoría de C13 | Casos que revisar |
| --- | --- | --- | --- |
| Claude | 20 | revisión | C13 (revisión humana: mezcla incidencia y factura) |
| GPT | 20 | revisión | C13 (revisión humana: mezcla incidencia y factura) |
| Gemini | 20 | revisión | C13 (revisión humana: mezcla incidencia y factura) |

Anota qué evidencia te hizo aceptar el resultado y qué revisarías antes de aplicarlo en tu trabajo.

**Evidencia para aceptar el resultado.** Las tres respuestas archivadas cumplen el esquema (20 identificadores y solo las cuatro categorías), coinciden con los veinte casos esperados y dejan C13 en revisión. Además, la comprobación rechaza la etiqueta «urgente», así que detecta categorías fuera del esquema.

**Qué revisaría antes de aplicarlo en mi trabajo.**

- Repetir la petición varias veces: al repetirla con Claude Sonnet 5.5 salió 19/20, porque C09 pasó de pedido a revisión.
- Aclarar en la petición qué significa «faltan datos». C09 pregunta por el estado de un pedido sin dar su número y admite las dos lecturas.
- Medir los aciertos además del formato: `practica.py verificar` termina sin error aunque una categoría válida sea incorrecta.
- Probar con más mensajes, ficticios o autorizados, parecidos a los de mi bandeja.
- Mantener la revisión humana en los casos con varias intenciones, como C13.
