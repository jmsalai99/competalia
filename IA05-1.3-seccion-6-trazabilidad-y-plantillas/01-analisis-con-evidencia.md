# Plantilla 1 · Análisis con evidencia

Caso: pedidos ficticios en un CSV. Decisión: qué filas se pueden incorporar
a un informe en unidades y cuáles necesita revisar una persona.

**Encargo para copiar a una sesión autorizada**

> Usa solo los fragmentos de ejemplo de lote.csv y el diccionario de
> PLANTILLA.md. Te indicaré la fila física de cada entrada. Relaciona cada
> afirmación con su fila o con la regla concreta. Separa hechos, inferencias
> y decisiones pendientes. Conserva el valor tanto antes como después de
> cualquier transformación. Si no consta una cantidad, indica «No consta»
> en el análisis y deja vacío el valor convertido. No inventes equivalencias
> ni confundas el cero que sí figura en el archivo con una ausencia.

| Fila e identificador | Dato original y unidad | Fuente o regla | Resultado o pendiente |
| --- | --- | --- | --- |
| Fila 2 · P-101 | 2 cajas | Regla `unidad`: cajas × 12. Regla `id`: primer registro válido de P-101 | **Hecho:** 24 unidades, ACEPTADO, regla `cajas × 12` guardada junto al original. **Inferencia por contrastar:** el factor 12 procede de la ficha del almacén, que no se ha entregado |
| Fila 3 · P-102 | No consta · unidades | Regla `cantidad`, columna Ausencia: «Enviar a revisión». Una ausencia no equivale a cero | **Hecho:** valor convertido vacío, REVISIÓN, «Falta la cantidad». **Decisión pendiente:** pedir la cantidad a la persona responsable de los datos |
| Fila 4 · P-101 | 9 unidades | Regla `id`: «Conservar el primer registro válido por referencia». El primero es la fila 2 | **Hecho:** valor convertido vacío, REVISIÓN, «Identificador repetido». **Inferencia por contrastar:** confirmar que es un duplicado y no una segunda línea del pedido (eso daría 33 unidades para P-101) |
| Fila 5 · P-103 | 3 kg | Regla `unidad`: solo unidades × 1 o cajas × 12. «No inventes una equivalencia para kg» | **Hecho:** se conservan 3 kg como entrada, valor convertido vacío, REVISIÓN, «Unidad fuera del diccionario». **Decisión pendiente:** la persona responsable del almacén debe confirmar el factor kg por producto |
| Fila 6 · P-104 | 0 unidades | Regla `cantidad`: «Entero no negativo. El cero es válido en este informe». Regla `unidad`: unidades × 1 | **Hecho:** 0 unidades, ACEPTADO. El cero figura en el archivo y no es una ausencia |

**Indicador:** 2 registros interpretables y trazables de 5 recibidos (40 %).
En revisión: 1 cantidad ausente (fila 3), 1 duplicado (fila 4) y 1 unidad no
admitida (fila 5). Descartes definitivos: 0.

Afirma solo lo que puedas comprobar. En la columna final, marca si se trata
de un hecho, una inferencia por contrastar o una decisión pendiente.
