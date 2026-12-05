# Diccionario de datos · lote ficticio

| Campo | Qué representa | Regla | Ausencia |
|---|---|---|---|
| id | Referencia del pedido | Conservar el primer registro válido por referencia | Enviar a revisión |
| cantidad | Cantidad original | Entero no negativo. El cero es válido en este informe | Enviar a revisión |
| unidad | Unidad del archivo | unidades × 1 o cajas × 12 en este ejercicio | Enviar a revisión |
| fila_origen | Fila física del CSV | Empieza en 2 porque la fila 1 es el encabezado | Conservar siempre |

El factor 12 es un dato ficticio de la ficha del almacén. En otro almacén,
comprueba la equivalencia por producto antes de convertir. No inventes una
equivalencia para kg. Guarda original, resultado y regla en el mismo registro.

| Fila | Resultado observado | Evidencia o decisión pendiente |
|---|---|---|
| | | |
| | | |
| | | |
