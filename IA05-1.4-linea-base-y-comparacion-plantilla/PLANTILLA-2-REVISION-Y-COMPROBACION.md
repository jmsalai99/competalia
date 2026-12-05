# Plantilla 2 · Revisión y comprobación · Comparación manual y asistida

Libro: «Comparacion-manual-y-asistida.xlsx». Las comprobaciones se hicieron en **copias** recalculadas con Excel 2013, con filas de prueba marcadas como «PRUEBA ficticia». El libro original no se ha modificado: tiene el mismo hash antes y después.

## Cómo registrar un intento en Mi práctica

| Columna | Qué anotar |
|---|---|
| Método / Dificultad | Escribe exactamente `Manual` o `Asistido`, y `Normal` o `Excepción`, con tilde. Si no, la fila no cuenta (ver la comprobación 4). |
| Caso | Siempre un identificador. Una fila sin Caso no cuenta. |
| Fuente | El mismo tipo de fuente en los dos intentos de cada par. |
| Minutos | El **tiempo total** del intento: primer intento + **trabajo rehecho** + **revisión**. La hoja no tiene columnas separadas, así que el desglose va en «Evidencia». |
| Aceptado 1/0 | El número `1` o `0`, con el **mismo criterio de aceptación** en los dos métodos. Nunca «sí», ni un «1» escrito como texto. |
| Correcciones | Cuántas veces hubo que corregir el resultado. |
| Evidencia o excepción | El desglose de minutos, el motivo de rechazo y qué se rehízo. |

Ejemplo de fila de prueba: `Asistido | Normal | PA1 | PDF de tarifas | 9 | 0 | 2 | 4 min + rehecho 3 + revisión 2, rechazado`.

## Comprobaciones

| Comprobación | Evidencia exacta | Decisión o dato pendiente |
|---|---|---|
| 1. Qué muestra el resumen cuando **ningún caso se acepta** | Escenario A: 4 intentos, todos con `Aceptado = 0`. En las cuatro filas (23-26), «Min/aceptado» se ve **vacía**. Es un texto `""` (`ESTEXTO = VERDADERO`) que sale de `=SI(E23=0;"";D23/E23)`. Muestra, minutos (5, 9, 8, 12) y correcciones sí se rellenan. | Es correcto que no se divida entre 0. Pero vacío **no significa «sin dato»**: significa «sin aceptados». Al leer el resumen, anota «sin aceptados» como pide Ficha.md, y no lo trates como un valor que falta ni como un tiempo bajo. |
| 2. El trabajo rehecho y la revisión cuentan aunque el intento se rechace | Escenario A: PA1 tiene 9 min (4 + rehecho 3 + revisión 2) y `Aceptado = 0`. D24 suma 9. En «Ejemplo», A3 (7 min, rechazado) suma en D26 = 11. | Se cumple. Los minutos de los intentos rechazados se mantienen en «Total min». |
| 3. Solo un método sin aceptados | Escenario B: Manual Normal da 4,00 y Asistido Normal queda vacío, con 9 min y 0 aceptados. | El vacío del asistido equivale a un coste por aceptado **infinito**: es peor que el manual, no mejor ni «no comparable». Para esa dificultad, decisión: **detener** el asistido. |
| 4. Errores de registro que la hoja no detecta | Escenario C: <br>• sin Caso → muestra 0; <br>• `Excepcion` sin tilde → muestra 0; <br>• `'1` como texto → aceptados 0 y Min/aceptado vacío; <br>• `sí` → aceptados 0. | **Riesgo:** un «1» escrito como texto produce un vacío **idéntico** al de un rechazo real. Controles antes de decidir: <br>(a) la suma de «Muestra» (C23:C26) es igual al número de filas registradas; <br>(b) cada vacío en «Min/aceptado» corresponde a intentos con `0` real en «Aceptado». |
| 5. Pares de la misma dificultad y el mismo criterio | En «Ejemplo», cada dificultad tiene 2 manuales y 2 asistidos con la misma fuente («PDF de tarifas» en Normal, «Código y contrato» en Excepción). | Se cumple en el ejemplo. En **Mi práctica** está pendiente: hay que registrar tus propios pares. |

## Decisión

**Sobre el resumen:** **aceptar** la hoja como instrumento, con dos condiciones.
1. Antes de leer el resumen, aplicar los controles (a) y (b) de la comprobación 4.
2. Leer todo «Min/aceptado» vacío como «sin aceptados», nunca como dato ausente ni como mejora.

Justificación: las fórmulas suman bien el trabajo rehecho y la revisión (comprobaciones 2 y 3) y evitan dividir entre cero (comprobación 1). Pero no distinguen un rechazo real de un error de registro (comprobación 4).

**Sobre el método, con los datos ficticios de «Ejemplo»:** **corregir una excepción**. Habría un piloto asistido solo para la dificultad Normal y las excepciones seguirían a mano. El detalle está en «COMPARACION-REVISION.md», apartado 4. Si en **Mi práctica** una dificultad queda sin aceptados en el asistido, la decisión para esa dificultad pasa a **detener**.

**Pendiente:** registrar en Mi práctica al menos un par manual-asistido de cada dificultad con tiempos reales. Sin esos datos, esta plantilla valida el instrumento, pero no permite decidir sobre tu práctica.
