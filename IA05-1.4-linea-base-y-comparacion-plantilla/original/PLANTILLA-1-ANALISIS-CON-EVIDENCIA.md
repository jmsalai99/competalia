# Plantilla 1 · Análisis con evidencia · Presupuestos de imprenta

Caso: presupuestos ficticios de una imprenta. Decisión: si la versión `candidata` puede sustituir a `base` sin cambiar los resultados que hay que conservar.

**Encargo para copiar a una sesión autorizada**

> En la carpeta «original», lee `Ficha.md`, `comprobar.py` y los archivos `app.py`, `lote.py` y `presupuesto.py` de `base` y de `candidata`. No edites nada. Ejecuta `python comprobar.py base` y `python comprobar.py candidata`, compara las dos carpetas con `diff -r base candidata` y llama a `calcular` directamente para aislar el caso. Aísla el caso que falla con una entrada mínima y cita el archivo y la línea de cada afirmación. Separa hechos, inferencias y decisiones pendientes. Distingue lo que hace el código de la regla que debe confirmar negocio. No propongas cambiar la prueba para que pase.

## Ejecución

| Comando | Resultado |
|---|---|
| `python comprobar.py base` | 2 de 2 correctas (`test_plazo_normal`, `test_plazo_vacio`) |
| `python comprobar.py candidata` | 1 de 2: `test_plazo_vacio` FAIL, `'Presupuesto: 50.00 EUR' != 'Presupuesto: 70.00 EUR'` |
| `diff -r base candidata` | Solo difiere `presupuesto.py:2` |
| `python -c "from presupuesto import calcular; …"` (dentro de cada carpeta) | Ver las filas «Aislado» y «Cadena vacía» |

## Análisis por caso

Los importes internos están en céntimos: `calcular` devuelve 5000 para 50,00 EUR.

| Caso y entrada | Dato original | Fuente o regla | Resultado o pendiente |
| --- | --- | --- | --- |
| Plazo normal · `app.py 100 --plazo normal` | 100 copias, `normal` | `comprobar.py:17` espera 50,00 EUR. `presupuesto.py:3`: copias × 50 céntimos | **Hecho:** 50,00 EUR en `base` y en `candidata`. Pasa en las dos. |
| Plazo urgente · `app.py 100 --plazo urgente` | 100 copias, `urgente` | `presupuesto.py:4-5`: suma 2000 céntimos | **Hecho:** 70,00 EUR en las dos versiones. **Hueco:** `comprobar.py` no tiene ninguna prueba con plazo urgente. |
| **Plazo vacío** · `app.py 100` | 100 copias, sin `--plazo`, que llega como `None` | `comprobar.py:20` espera 70,00 EUR. `base/presupuesto.py:2`: `plazo or "urgente"`. `candidata/presupuesto.py:2`: `plazo or "normal"` | **Hecho:** `base` da 70,00 EUR y `candidata`, 50,00 EUR (−20 EUR). Según `diff -r`, es la única línea distinta entre las dos carpetas. **Decisión pendiente:** qué plazo se aplica cuando no consta (ver la regla más abajo). |
| Aislado en la función · `calcular(100, None)` | `None` | Ídem | **Hecho:** `base` 7000 y `candidata` 5000. Con 200 copias, 12000 frente a 10000: la diferencia es siempre de 20 EUR, cualquiera que sea el número de copias. |
| Cadena vacía · `calcular(100, "")` | `""` | `plazo or …` trata `""` igual que `None` | **Hecho:** igual que el plazo vacío (7000 frente a 5000). Desde la línea de órdenes, `--plazo ""` se rechaza (`base/app.py:7`, `choices`). **Inferencia por contrastar:** otro canal de entrada que envíe `""` recibiría el mismo trato que un plazo ausente. |
| Lote A-01 · `lote.py` | 100 copias, `normal` | `base/lote.py:3` | **Hecho:** 50,00 EUR en las dos versiones. |
| Lote A-02 · `lote.py` | 100 copias, `None` | `base/lote.py:3` y `candidata/lote.py:3` | **Hecho:** 70,00 EUR en `base` y 50,00 EUR en `candidata`. El cambio afecta también a los lotes, no solo a la línea de órdenes. |
| Recargo urgente | +2000 céntimos | `presupuesto.py:5` | **Hecho:** el recargo es fijo, no proporcional a las copias. **Inferencia por contrastar:** ninguna fuente de negocio entregada confirma que deba ser fijo. No forma parte del cambio, pero conviene preguntarlo a la vez. |
| Cero copias · `app.py 0` | 0 copias, sin plazo | `app.py:6` (`type=int`): no hay ninguna validación de las copias | **Hecho:** `base` da 20,00 EUR (solo el recargo) y `candidata`, 0,00 EUR. Ninguna versión rechaza 0 copias ni números negativos. **Decisión pendiente:** si se admite un pedido de 0 copias. No forma parte del cambio. |

**Indicador:** `candidata` conserva 1 de las 2 pruebas (50 %). De las 7 entradas ensayadas en las filas 1-7 de la tabla, **4** cambian de importe: `app.py 100`, `calcular(100, None)`, `calcular(100, "")` y el lote A-02. Las 4 tienen el plazo ausente o vacío. Las 3 con plazo explícito no cambian. La fila de cero copias, añadida en la revisión, también cambia (20 frente a 0 EUR) por la misma causa.

## Regla que debe confirmar negocio

> **Cuando un pedido no indica plazo, ¿qué debe pasar? ¿Se presupuesta como urgente (resultado de `base`: 100 copias = 70 EUR), como normal (resultado de `candidata`: 50 EUR) o se rechaza el pedido hasta que indique un plazo?**

Fuente de qué versión es cada cosa: «Ficha.md» toma `base` como resultado a conservar (líneas 5 y 7) y describe `candidata` como el «cambio ensayado: plazo vacío pasa a normal» (línea 6). Ninguna fuente dice cuál de las dos está en producción ni por qué se ensaya el cambio. Si el cambio no fuera intencionado, la decisión sería descartar `candidata` sin necesidad de consultar a negocio.

Preguntas asociadas:
1. ¿Un plazo enviado como texto vacío equivale a «sin plazo»?
2. Si el plazo por defecto pasa a normal, ¿desde qué fecha se aplica y qué se hace con los presupuestos ya emitidos sin plazo?
3. ¿El recargo urgente es un importe fijo de 20 EUR o depende del número de copias?
4. ¿Se admite un pedido de 0 copias? Hoy `base` lo presupuesta en 20 EUR.

Respuesta de negocio (2026-12-05): **sin plazo = urgente**. Se mantiene la regla de `base` (100 copias = 70 EUR).

**Aplicado (opción A):** en `candidata/presupuesto.py:2`, `plazo or "normal"` vuelve a ser `plazo or "urgente"`. Resultado: `comprobar.py base` y `comprobar.py candidata` dan 2/2 OK, `diff -r base candidata` no muestra diferencias y el lote A-02 vuelve a 70,00 EUR. El «cambio ensayado» queda descartado. `comprobar.py` no se ha tocado.

**Prueba añadida (2026-12-05):** `test_plazo_urgente` en `comprobar.py` espera 70,00 EUR con `--plazo urgente`. `base` y `candidata` dan 3/3 OK. En una copia con el recargo roto, la prueba falla, así que detecta el error.

Siguen abiertas las preguntas sobre el texto vacío, el recargo fijo y las 0 copias.

## Decisión

**Detener** `candidata` hasta que negocio confirme la regla. Coincide con «Ficha.md».

**Resuelto el 2026-12-05:** negocio confirma «urgente». Se descarta el cambio y se aplica la opción A (ver la respuesta de negocio más arriba).
- Si confirma «urgente», se descarta `candidata`.
- Si confirma «normal», se actualiza `comprobar.py:20` a 50,00 EUR, citando esa confirmación, se añade una prueba de plazo urgente y se vuelven a ejecutar las dos versiones.

Afirma solo lo que puedas comprobar. Todo lo marcado como **Hecho** se ha obtenido el 2026-12-05 con los comandos del apartado «Ejecución» y con los que figuran en la tabla.

## Segunda lectura

La hizo un revisor independiente, que solo usó la carpeta «original» y Ficha.md y volvió a ejecutarlo todo en una copia. Veredicto: **corregir**. Confirmó que la decisión de detener está bien apoyada en `comprobar.py:20` y `Ficha.md:9`.

- **Confirmó:** las dos ejecuciones, todas las filas de la tabla, los números de línea citados y que el borrador no propone cambiar la prueba sin confirmación.
- **Objeciones, todas ya corregidas en este documento:**
  1. El indicador decía que cambiaban 3 entradas de 7, pero son 4, porque `None` y `""` se habían contado juntos.
  2. «Como ahora» y «propuesta de la candidata» no tenían fuente. Ahora se citan las líneas 5-7 de Ficha.md y se dice qué no consta.
  3. La pregunta para negocio solo daba dos opciones. Ahora incluye rechazar el pedido sin plazo.
  4. El encargo no incluía `candidata/app.py`, `candidata/lote.py`, el `diff` ni las llamadas a `calcular`. Ahora sí.
  5. Faltaba el caso de 0 copias: `base` cobra 20 EUR. Se añade como fila y como pregunta 4.
  6. La fila del lote A-02 no citaba `candidata/lote.py:3`. Ahora la cita.
- **Entrada alternativa del revisor:** `app.py 0` y `app.py -10`. Cambia la diferencia de 20 EUR debida al plazo por defecto. Se mantiene que ninguna versión valida las copias, y que `calcular(100, "Urgente")`, en mayúsculas, no aplica el recargo en ninguna de las dos.
