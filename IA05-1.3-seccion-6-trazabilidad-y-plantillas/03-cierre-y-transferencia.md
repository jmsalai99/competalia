# Plantilla 3 · Cierre y uso en el trabajo

| Medición | Mi resultado |
| --- | --- |
| Registros recibidos | 5 (filas físicas 2 a 6 de `lote.csv`) |
| Registros interpretables y trazables | 2 (fila 2 · P-101 → 24 unidades; fila 6 · P-104 → 0 unidades) |
| Proporción y tamaño de la muestra | 40 % (2 de 5). Muestra pequeña: solo vale para este lote ficticio |
| Registros con cantidad ausente | 1 (fila 3 · P-102) |
| Registros con identificador duplicado | 1 (fila 4 · P-101, repite la fila 2) |
| Registros con unidad no admitida | 1 (fila 5 · P-103, 3 kg) |
| Descartes definitivos | 0 (las filas 3, 4 y 5 siguen en revisión) |

Decisión (aceptar, corregir o detener) y evidencia que la respalda:
**Aceptar.** Las filas 2 y 6 cumplen las reglas de `id`, `cantidad` y `unidad`
de PLANTILLA.md y conservan original, resultado y regla en `normalizados.csv`.
Las filas 3, 4 y 5 quedan en `revision.csv` con su motivo y sin valor
convertido. La prueba `python -m unittest -v` termina en `OK`.

Dato o regla pendiente y persona que puede confirmarla:
- Factor de conversión de kg por producto (fila 5): responsable de almacén,
  que mantiene la ficha de producto.
- Cantidad de P-102 (fila 3): responsable de datos de pedidos.
- Si la fila 4 es un duplicado o una segunda línea de P-101: responsable de
  datos de pedidos.

## Tres líneas para esta semana

1. Tarea concreta que haré con datos autorizados:
2. Dato, fila o versión que comprobaré antes de aceptar el resultado:
3. Tiempo que estimo ahorrar y cómo lo mediré:
