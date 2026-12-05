# Plantilla 2 · Segunda lectura y transferencia

Haz la revisión en una sesión nueva o pide a otra persona que la haga.
Entrega lote.csv, PLANTILLA.md y las dos salidas sin enviar datos reales.

**Encargo para copiar**

> Contrasta el borrador con el CSV original y el diccionario. Identifica
> una afirmación que pueda cambiar nuestra decisión y que carezca de fuente.
> Comprueba una unidad ambigua, el identificador duplicado y la diferencia
> entre cero y una cantidad vacía. Cita la fila o regla exacta. Propón una
> entrada alternativa y di qué debe cambiar y qué debe mantenerse. Termina
> con aceptar, corregir o detener y justifica la decisión con evidencia.

| Comprobación | Evidencia exacta | Tu decisión o dato pendiente |
| --- | --- | --- |
| La unidad original autoriza la transformación. | Regla `unidad`: «unidades × 1 o cajas × 12». En la fila 2 (`P-101,2,cajas`) la salida es `24, cajas × 12`. En la fila 5 (`P-103,3,kg`) el motivo es «Unidad fuera del diccionario» y el resultado queda vacío. Además: «No inventes una equivalencia para kg». | La fila 2 se acepta. La fila 5 se conserva en revisión con 3 kg como entrada. **Falta el factor kg por producto.** Debe confirmarlo la persona responsable de los datos o del almacén (la que mantiene la ficha). |
| El duplicado se mantiene separado del primer registro válido. | Regla `id`: «Conservar el primer registro válido por referencia». La fila 2 está aceptada en `normalizados.csv`. La fila 4 (`P-101,9,unidades`) está en `revision.csv` con «Identificador repetido» y sin unidades. | Se mantienen separados. Pendiente: confirmar que la fila 4 es un duplicado y no una segunda línea del mismo pedido. Si fuera lo segundo, P-101 sumaría 33 unidades y no 24. |
| El cero de origen y el campo vacío tienen salidas distintas. | En la fila 6 (`P-104,0,unidades`) la salida es `0`, ACEPTADO. En la fila 3 (`P-102,,unidades`) la cantidad original y el resultado quedan vacíos, en REVISIÓN, con «Falta la cantidad». Regla: «El cero es válido». Para la ausencia: «Enviar a revisión». | Las salidas son distintas y la decisión es correcta. En el análisis, la fila 3 figura como «No consta». |
| La persona responsable puede localizar el dato que falta. | `revision.csv` conserva `fila_origen`, `id`, la cantidad y la unidad originales y el `motivo` de cada fila. | Las filas se localizan bien. Ningún material nombra a una persona, así que se asignan cargos: responsable de almacén para el factor kg (fila 5) y responsable de datos de pedidos para la cantidad de P-102 (fila 3) y el duplicado (fila 4). |
| Caso alternativo y resultado comprobable. | Añadí `P-105,1,cajas` en una copia. Resultado: `7,P-105,1,cajas,12,cajas × 12,ACEPTADO`. | **Cambia** lo siguiente: aparece la fila 7 aceptada y el indicador pasa a 3 de 6 (50 %). **Se mantiene** lo demás: las filas 2 y 6 no cambian, las 3, 4 y 5 siguen en revisión con los mismos motivos y la prueba congelada se ejecuta sobre el lote original. |

Si falta el factor de conversión para kg, conserva la fila para revisión e
identifica quién puede confirmarlo.

## Prueba ejecutada: `python -m unittest -v`

```text
test_salida_y_trazabilidad (test_trazabilidad.Lote.test_salida_y_trazabilidad) ... ok
Ran 1 test in 0.067s
OK
```

La prueba vuelve a generar las dos salidas y comprueba cuatro cosas:
`normalizados.csv` contiene exactamente las filas 2 (24 unidades) y 6
(0 unidades); la fila 2 conserva `2`, `cajas` y `cajas × 12`; `revision.csv`
contiene las filas 3, 4 y 5 con sus tres motivos; y ninguna fila en revisión
tiene valor convertido.

## Por qué solo se aceptan 2 de las 5 filas

| Fila | Línea del CSV | Control de `normalizar.py` | Regla de PLANTILLA.md | Resultado |
| --- | --- | --- | --- | --- |
| 2 | `P-101,2,cajas` | Supera todos los controles | cajas × 12; primer registro válido de P-101 | ACEPTADO · 24 |
| 3 | `P-102,,unidades` | `not texto`: la cadena está vacía | Ausencia de `cantidad`: «Enviar a revisión» | REVISIÓN · Falta la cantidad |
| 4 | `P-101,9,unidades` | `pedido in vistos`: P-101 ya se aceptó en la fila 2 | `id`: «Conservar el primer registro válido por referencia» | REVISIÓN · Identificador repetido |
| 5 | `P-103,3,kg` | `unidad not in REGLAS`: solo existen `unidades` y `cajas` | `unidad`: unidades × 1 o cajas × 12; «No inventes una equivalencia para kg» | REVISIÓN · Unidad fuera del diccionario |
| 6 | `P-104,0,unidades` | Supera todos los controles | `cantidad`: «El cero es válido en este informe» | ACEPTADO · 0 |

**Cero frente a vacío.** El script compara el texto antes de convertirlo
a número. `"0"` es una cadena con un carácter, así que pasa el control
`not texto` y la comprobación de entero, y sale como 0 unidades. En cambio,
`""` no tiene contenido: se detiene en «Falta la cantidad» y el campo
`unidades` queda vacío, no a 0. Si se convirtiera a número antes de
comprobarlo, las dos filas podrían confundirse.

**Duplicado.** La fila 4 no sustituye ni se suma a la fila 2. P-101 se acepta
una vez con 24 unidades, y la fila 4 queda en revisión con sus 9 unidades
originales intactas para que la persona responsable decida.

**3 kg.** No hay ninguna regla para kg, así que no se convierte nada. Se
conservan `3` y `kg` como entrada y la fila espera a que la persona
responsable confirme el factor por producto.

Por eso el indicador es 2 de 5 (40 %). Las otras 3 filas no se descartan:
cada una espera un dato concreto (cantidad, confirmación del duplicado o
factor kg) que puede desbloquearla.

**Afirmación sin fuente que podría cambiar la decisión:** la aceptación de la
fila 2 depende del factor «cajas × 12». Ese factor solo aparece en la regla del
diccionario, que lo atribuye a una «ficha del almacén» no entregada. Si el
factor no fuera 12, la fila 2 dejaría de valer 24 unidades. Para el ejercicio
la regla del diccionario sirve como fuente; con datos reales habría que pedir
la ficha. Ninguna afirmación asigna una equivalencia a los kg.

**Decisión: aceptar.** Las filas 2 y 6 pasan al informe porque cumplen las
reglas de `id`, `cantidad` y `unidad`, y conservan original, resultado y
regla. Las filas 3, 4 y 5 siguen en revisión con su motivo y sin valor
convertido. No hay descartes definitivos. La prueba `python -m unittest -v`
termina en `OK`.
