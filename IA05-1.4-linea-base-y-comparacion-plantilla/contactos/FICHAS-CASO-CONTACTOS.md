# Fichas rellenadas del importador de contactos

Basadas en «PLANTILLAS.md». Las filas del CSV se numeran como las numera
`importar.py`: la cabecera es la línea 1 y la primera fila de datos es la «Fila 2».

## 1. Delimita el encargo

| Afirmación | Fuente | Estado | Efecto si cambia |
|---|---|---|---|
| El importador recibe un CSV con correo y nombre. | inicial/lote.csv, línea 1 (`email,nombre`) | Hecho del ejercicio | Cambia el esquema de entrada. |
| Ya existe un contacto con el mismo correo que la primera fila del lote. | inicial/lote.csv fila 2 (`PEDIDOS@example.test`) e inicial/agenda.json, clave `pedidos@example.test` («Alicia») | Hecho, pero solo si el correo no distingue mayúsculas | Es un caso de contacto duplicado si se adopta el correo como identificador. |
| El código pasa el correo a minúsculas y quita espacios antes de compararlo. | inicial/importar.py, línea 10 | Hecho del código | Sin esa normalización, la fila 2 sería un alta y no un duplicado. |
| El correo, sin distinguir mayúsculas, sirve para identificar duplicados en este ejercicio. | Acordar la regla del contrato | Criterio por validar | Define qué filas se tratan como duplicado. |
| El duplicado debe conservar al contacto existente. | Decisión de producto | Pendiente hasta confirmación | Cambia qué se escribe en la agenda. |
| La fila 4 no tiene correo (`,Sin correo`). | inicial/lote.csv, fila 4 | Hecho | Debe informarse sin tocar la agenda. |
| La fila 3 trae un nombre con tilde (`Ángela`) y un correo nuevo. | inicial/lote.csv fila 3; esa clave no está en agenda.json | Hecho | Es la única alta prevista. Hay que guardar el nombre íntegro en UTF-8. |
| `vacio.csv` solo tiene cabecera. | inicial/vacio.csv | Hecho | No debe producir líneas de informe ni cambios. |
| `importar.py` no escribe `agenda.json`: solo imprime el resultado. | inicial/importar.py, bloque `__main__` | Hecho del código | La «segunda pasada» no se puede comprobar en disco volviendo a ejecutar el comando. Solo se puede comprobar en memoria (`comprobar.py`). |

**Objetivo**
Incorporar a la agenda los contactos válidos del CSV sin alterar los existentes. Cada fila debe dar un resultado (`CREADA`, `DUPLICADA` o `INCOMPLETA`), y repetir el mismo lote no debe cambiar nada.

**Quién decide**
Producto decide la política de duplicados (conservar o sobrescribir). También valida que el correo, normalizado en minúsculas y sin espacios, identifica al contacto. Desarrollo implementa la regla y la comprueba. Al rellenar esta ficha, antes de ejecutar, la regla estaba pendiente. En el caso ficticio, Producto decide conservar el contacto anterior (LEEME.txt, paso 3). Que el correo sin mayúsculas sea el identificador solo queda implícito en `comprobar.py`, que espera `DUPLICADA` para la fila 2.

**Qué tiene que confirmar Producto antes de importar**
1. Si el identificador es el correo sin distinguir mayúsculas ni espacios. Así, `PEDIDOS@example.test` y `pedidos@example.test` serían el mismo contacto.
2. Si ante un duplicado se conserva el nombre de la agenda («Alicia») o se sobrescribe con el del CSV («Nombre del CSV»).
3. Si una fila sin nombre se rechaza como `INCOMPLETA`, igual que una sin correo.
4. Si el informe de un duplicado debe mostrar el nombre que se descarta, para que no se pierda sin dejar rastro.

**Decisiones excluidas**
Validar el formato del correo, fusionar nombres, decidir qué pasa con dos filas del mismo CSV que tengan el mismo correo, y guardar la agenda en disco.

**Campos de entrada y salida por fila**
- Entrada: `email` (texto; se normaliza con `strip().lower()`) y `nombre` (texto; se aplica `strip()` y se conserva tal cual, con tildes).
- Salida por fila: `Fila N: CREADA | DUPLICADA | INCOMPLETA`. Al final, la agenda resultante (`correo: nombre`).

Petición para copiar: abre «ENCARGO.txt».

## 2. Contrasta la propuesta y decide

Ejecuté `python comprobar.py` y `python importar.py lote.csv agenda.json` sobre copias de «inicial» y «revisado».

| Caso | Entrada / evidencia | Comportamiento esperado tras confirmar la regla | Resultado observado |
|---|---|---|---|
| Duplicado | Fila 2 y clave `pedidos@example.test` | Informa del duplicado y conserva a Alicia. | inicial: `Fila 2: ACTUALIZADA` y Alicia pasa a ser «Nombre del CSV» (FALLO). revisado: `Fila 2: DUPLICADA` y se conserva Alicia (OK). |
| Alta con tilde | Fila 3, Ángela | Guarda a Ángela con su nombre íntegro. | Ambas carpetas: `Fila 3: CREADA`, `ventas@example.test: Ángela` (OK). |
| Fila incompleta | Fila 4, sin correo | Informa del motivo. La fila no toca la agenda. | Ambas carpetas: `Fila 4: INCOMPLETA` y la agenda no cambia. PARCIAL: la agenda queda intacta, pero el informe no dice el motivo (falta el correo), aunque el comportamiento esperado lo pide. |
| Segunda pasada | El mismo CSV por segunda vez | Sin cambios adicionales en la agenda. | inicial: FALLO por el informe. La agenda no cambia en la segunda pasada, pero las filas 2 y 3 salen `ACTUALIZADA` en vez de `DUPLICADA`. revisado: `DUPLICADA, DUPLICADA, INCOMPLETA` y la agenda es idéntica a la de la primera pasada (OK). |
| Archivo vacío | vacio.csv | Conserva la agenda. | Ambas carpetas: ninguna línea de informe y la agenda queda igual (OK). |
| Comprobación de conjunto | Agenda antes y después | Solo añade el contacto válido previsto. | inicial: FALLO (cambia Alicia). revisado: solo añade `ventas@example.test` (OK). |

**Conclusiones con evidencia / total revisado**
- revisado: 6/6 controles OK. inicial: 2/6 OK; fallan los 4 controles que dependen de la política de duplicados, como anuncia LEEME.txt en el paso 2.
- La diferencia entre las dos carpetas está solo en `importar.py`. Los datos y `comprobar.py` son idénticos.
- RESPUESTA-DEL-VIDEO.txt acierta en los hechos: la fila 2 sale `ACTUALIZADA`, la fila 4 sale `INCOMPLETA` y el script no guarda el JSON. Pero su PRUEBA («comprobar que la fila 2 da ACTUALIZADA») confirma el comportamiento del código, no la política adoptada. Con la regla de conservar, el resultado esperado es `DUPLICADA`.
- LEEME.txt (paso 4) dice que el comando modifica la agenda, pero no es así. Comprobé `agenda.json` byte a byte después de ejecutarlo y no había cambiado.

**Decisión pendiente o riesgo que impide aceptar**
- No hay nada definido para una fila sin nombre. Hoy se marca como `INCOMPLETA` por el código, no por una regla acordada.
- Ninguna prueba cubre dos filas del mismo CSV con el mismo correo. Con «revisado», la segunda saldría `DUPLICADA` frente a la primera.
- No se guarda nada en disco, así que la idempotencia solo está probada en memoria.
- El informe de la fila incompleta no dice el motivo.
- El código no comprueba las columnas del CSV. Si falta `email` o `nombre`, todas las filas salen `INCOMPLETA` sin ningún aviso de esquema.

**Resultado de revisión (aceptar, corregir o detener)**
**Aceptar «revisado»** para el caso ficticio, en el que Producto ya ha decidido conservar el contacto anterior (LEEME.txt, paso 3). Queda una corrección menor pendiente: que el informe de `INCOMPLETA` diga el motivo. Para un caso real, aceptarlo solo cuando Producto confirme por escrito los puntos 1 y 2 de la ficha 1.

**Variante para repetir**
Añadir a una copia del lote una fila ficticia sin nombre, por ejemplo `nuevo@example.invalid,`. Antes de cambiar el importador, definir el resultado esperado: `Fila 5: INCOMPLETA`, la agenda sin cambios y un informe que indique «falta el nombre».

## 3. Registro de la decisión

- **Decisión:** ante un correo que ya existe (sin distinguir mayúsculas), se conserva el contacto de la agenda y la fila se informa como `DUPLICADA`. Se adopta `revisado/importar.py`.
- **Evidencia:** `revisado/comprobar.py` da 6/6 OK y `inicial/comprobar.py` da 2/6. La salida por fila de «revisado» es `Fila 2: DUPLICADA`, `Fila 3: CREADA` y `Fila 4: INCOMPLETA`. La agenda final solo añade `ventas@example.test: Ángela`.
- **Condición que obliga a detener la importación:** cualquiera de estos casos:
  - un nombre que ya estaba en la agenda cambia tras la importación;
  - una segunda pasada del mismo lote modifica la agenda o informa `CREADA`;
  - con el lote de prueba, `comprobar.py` no da 6/6. Con un lote real, la agenda después de importar no es igual a la de antes más las filas `CREADA`;
  - el CSV no trae exactamente las columnas `email,nombre`. Hay que comprobarlo a mano antes de importar, porque el código no lo valida;
  - en un caso real, Producto no ha confirmado por escrito la política de duplicados. En el caso ficticio ya está confirmada (LEEME.txt, paso 3).

## 4. Segunda lectura

La hizo un revisor independiente, que solo usó esta ficha y los archivos citados, y volvió a ejecutar las pruebas sobre una copia. Veredicto: **corregir**.

- Confirmó las afirmaciones sobre datos, código y resultados (2/6 frente a 6/6). También confirmó que `importar.py` no escribe `agenda.json` y que entre las dos versiones solo cambia la regla de duplicados.
- Objeciones, todas ya corregidas en esta ficha:
  1. La ficha decía que Producto no había confirmado la regla, pero aceptaba la propuesta. Ahora distingue entre el momento de rellenar la ficha y el caso ficticio (LEEME.txt, paso 3).
  2. La segunda pasada de «inicial» falla por el informe, no porque vuelva a sobrescribir.
  3. La fila incompleta no informa del motivo. Ahora figura como PARCIAL.
  4. La condición de 6/6 solo sirve para el lote de prueba, y el código no valida las columnas. Las dos cosas se han añadido a la condición de detención.
- Resultado tras corregir: se mantiene **aceptar «revisado»** para el caso ficticio. Queda pendiente que el informe de `INCOMPLETA` diga el motivo.

## 5. Comprobar la fuente y limitar la conclusión

Antes de autorizar el uso del resultado de `revisado`, cada dato del que depende la decisión se localiza en su fuente. Se comprueba su unidad y su periodo, y solo se repite el paso afectado: `comprobar.py` sobre una copia de `revisado`.

### 5.1 Dato por dato

| Dato que usa la decisión | Dónde está en la fuente | Unidad o formato | Periodo o versión | Estado |
|---|---|---|---|---|
| La fila 2 tiene el correo `PEDIDOS@example.test` | `lote.csv`, línea 2 | Texto. Solo coincide con la agenda si se pasa a minúsculas (`importar.py:10`). | Sin fecha | **Respaldado** |
| La agenda ya tiene `pedidos@example.test` → «Alicia» | `agenda.json`, línea 2 | Clave = correo, valor = nombre | **Sin fecha ni versión** | Respaldado como dato. **No consta** que sea la agenda vigente en el momento de importar. |
| La fila 3 es «Ángela», con tilde | `lote.csv`, línea 3, bytes `c3 81` | UTF-8, «Á» compuesta (NFC) | Sin fecha | **Respaldado** |
| La fila 4 no tiene correo | `lote.csv`, línea 4 (`,Sin correo`) | Campo vacío, no un espacio | — | **Respaldado** |
| `vacio.csv` solo tiene la cabecera | `vacio.csv`, línea 1 | — | — | **Respaldado** |
| Los datos de `inicial` y `revisado` son los mismos | `cmp` de `lote.csv`, `agenda.json` y `vacio.csv` | Byte a byte | — | **Respaldado**: solo cambia `importar.py` |
| Producto decide conservar el contacto anterior | `LEEME.txt`, paso 3 | — | Solo en el caso ficticio | **Respaldado para el ejercicio.** Para un caso real **no consta**. |
| Una fila = un contacto, sin unidades que convertir | `importar.py:9-19` | Una fila → un estado | — | **Respaldado** |

**Paso repetido:** `python comprobar.py` sobre una copia de `revisado` da **6/6 OK**. `importar.py` da `Fila 2: DUPLICADA`, `Fila 3: CREADA` y `Fila 4: INCOMPLETA`. La agenda resultante es Alicia, Equipo de soporte y Ángela. No se ha repetido nada más, porque ningún otro dato ha cambiado.

**Dato que no aparece:** el **periodo de la agenda**. Ni `agenda.json` ni el enunciado dicen de qué fecha o versión es. Que la fila 2 sea un duplicado y que una segunda pasada no cambie nada solo vale frente a **esta** agenda. Si la agenda real ha cambiado, hay que volver a hacer la comparación.

### 5.2 Criterio sectorial aplicado al resultado

> El contrato decide explícitamente cómo informar cada fila y qué queda sin modificar. No presupone una política de sobrescritura ni elimina registros por ausencia de datos.

| Requisito | Resultado de `revisado` | ¿Cumple? |
|---|---|---|
| Informa cada fila explícitamente | Las 3 filas tienen un estado: `DUPLICADA`, `CREADA` e `INCOMPLETA`. `INCOMPLETA` no dice el motivo (falta el correo), aunque la ficha 2 lo espera. | **Parcial** |
| Decide qué queda sin modificar | Alicia y `soporte@example.test` siguen igual. Solo se añade `ventas@example.test`. | **Sí** |
| No presupone una política de sobrescritura | Conserva porque Producto lo decidió en el caso ficticio (LEEME.txt, paso 3). En un caso real esa política no consta. | **Sí en el ejercicio; pendiente en un caso real** |
| No elimina registros por ausencia de datos | La fila 4, sin correo, no toca la agenda. `soporte@example.test`, que no aparece en el lote, se conserva. | **Sí** |

### 5.3 Conclusión limitada

- **Autorizado:** usar el resultado de `revisado` **solo en el caso ficticio**, con la agenda y el lote de esta carpeta. Lo respaldan todos los datos de 5.1 y el paso repetido da 6/6.
- **Decisiones pendientes:**
  - el periodo o la versión de la agenda frente a la que se importa;
  - la política de duplicados en un caso real (Producto);
  - el motivo en el informe de `INCOMPLETA`.
- **Condición para detener:**
  - se importa contra una agenda distinta de la comprobada sin repetir el paso;
  - el informe de una fila no tiene estado;
  - cambia un nombre que ya existía;
  - desaparece un contacto.
