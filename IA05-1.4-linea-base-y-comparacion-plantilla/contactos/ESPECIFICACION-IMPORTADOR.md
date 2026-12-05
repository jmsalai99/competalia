# Especificación del importador de contactos

Define qué debe hacer el importador antes de proponer cómo implementarlo. Este documento no contiene código.

Cada regla lleva su estado:

| Estado | Significado |
|---|---|
| **Hecho** | Comportamiento observado en `revisado/importar.py`. |
| **Decidido** | Adoptado en el caso ficticio (LEEME.txt, paso 3). |
| **Propuesta** | Pendiente de que Producto la confirme. |

Para observar los hechos, ejecuté `revisado/importar.py` sobre CSV de prueba creados en una carpeta temporal, con correos `@example.invalid`.

## 1. Esquema

### 1.1 Archivo de entrada

| Regla | Estado |
|---|---|
| CSV con codificación UTF-8, separado por comas, con cabecera en la primera línea. | Hecho |
| Columnas obligatorias: `email` y `nombre`, escritas así, en minúsculas. El orden da igual, porque se leen por nombre. Las columnas extra se ignoran. | Hecho |
| Si falta `email` o `nombre` en la cabecera, se rechaza el archivo entero con el error `ESQUEMA`. Hoy, en cambio, todas las filas salen `INCOMPLETA` sin aviso (ver 2.1). | Propuesta |
| Una cabecera en mayúsculas (`Email,Nombre`) se acepta igual que en minúsculas. Hoy todas las filas salen `INCOMPLETA`. | Propuesta |
| Se acepta UTF-8 con BOM, que es como guarda Excel «CSV UTF-8». | Propuesta |

### 1.2 Campos por fila

| Campo | Normalización | Válido si… | Estado |
|---|---|---|---|
| `email` | Quitar espacios **exteriores** y pasar a minúsculas. | No está vacío después de normalizar. | Hecho |
| `email` | — | Tiene exactamente una `@` con texto a cada lado y no contiene espacios internos. Hoy se aceptan `no-es-correo` y `a b@example.invalid`. | Propuesta |
| `email` | ¿Normalizar también a NFC? | — | Pendiente |
| `nombre` | Quitar espacios exteriores. Se conservan las tildes, la ñ y las mayúsculas. | No está vacío después de normalizar. | Hecho |
| `nombre` | Normalizar a Unicode NFC. Hoy un «Ángela» en forma descompuesta (NFD) se guarda tal cual: se ve igual, pero son bytes distintos. | — | Propuesta |

### 1.3 Salida

- **Agenda:** objeto JSON `{correo normalizado: nombre}` en UTF-8, con las tildes escritas literalmente («Á») y no como secuencias de escape (`\u00c1`). Hoy no se guarda en disco: solo se imprimen líneas `correo: nombre` (Hecho). Cuando se guarde, un fallo a mitad de la importación no puede dejar la agenda a medias: debe quedar como estaba o con todas las filas válidas aplicadas (Propuesta).
- **Informe por fila:** `Fila N: ESTADO[: motivo]`.
  - `N` es la línea física del archivo donde empieza la fila; la cabecera es la línea 1 (Propuesta). Hoy, si hay una línea en blanco o un campo entre comillas con salto de línea, la numeración se desplaza (ver 2.2).
  - Los estados posibles son `CREADA`, `DUPLICADA` e `INCOMPLETA`.
- **Resumen final:** total de filas leídas, número de filas por estado y líneas en blanco ignoradas (Propuesta).

### 1.4 Contrato por fila

Cada fila de datos produce **exactamente una** línea de informe y **un único** efecto sobre la agenda. Las líneas totalmente en blanco no son filas: no se informan, pero cuentan en el resumen. Si hay un error de archivo (2.1), no se informa ninguna fila. *(Propuesta. Hoy, con un archivo en Latin-1, se informan filas antes de que el programa falle.)*

Orden de evaluación de cada fila:
1. **¿Está incompleta?** Si sí, sale `INCOMPLETA` con **un solo** motivo, el primero que se cumpla de esta lista: «fila vacía», «falta el correo», «correo no válido», «falta el nombre».
2. **¿Es un duplicado?** Si sí, sale `DUPLICADA`.
3. **En otro caso**, sale `CREADA`.

| Estado | Cuándo | Efecto en la agenda | Formato | Estado de la regla |
|---|---|---|---|---|
| `INCOMPLETA` | Falta el correo o el nombre, o el correo no es válido (2.2). | Ninguno | `Fila N: INCOMPLETA: <motivo>` | Hecho: se evalúa primero y no tiene efecto. Propuesta: el motivo, su orden y la validación del correo. |
| `DUPLICADA` | El correo normalizado ya está en la agenda, o ya salió `CREADA` en una fila anterior del mismo lote. Una fila anterior `INCOMPLETA` con ese correo **no** cuenta. | Caso ficticio: ninguno. Caso real: lo que decida Producto (pregunta 10). | `Fila N: DUPLICADA[: se conserva «X», se descarta «Y»]` | Ya en la agenda: Decidido en el caso ficticio. Mismo lote: Hecho, pendiente de confirmar (pregunta 3). Formato: Propuesta (pregunta 4). |
| `CREADA` | Correo no vacío y nuevo, y nombre no vacío. Lo de «correo válido» depende de la pregunta 2. | Añade un contacto `correo: nombre`. | `Fila N: CREADA` | Hecho; validación del correo: Propuesta |

Este contrato **no tiene** un estado `ACTUALIZADA`. Si Producto decide sobrescribir (pregunta 10), habrá que añadirlo con su propio estado, su efecto y su formato de informe, y revisar el apartado 1.5.

### 1.5 Qué queda sin modificar

Hoy `importar.py` no guarda la agenda en disco, así que estas garantías se comprueban sobre la agenda en memoria. Tendrán que seguir cumpliéndose cuando se guarde.

| Garantía | Estado |
|---|---|
| Los contactos de la agenda que no aparecen en el lote se conservan. La importación solo añade; no sincroniza ni sustituye la agenda. | Hecho |
| El nombre de un contacto existente no cambia, venga lo que venga en el CSV. | Decidido **solo en el caso ficticio**. En un caso real depende de la pregunta 10. |
| Una fila con un correo existente y el nombre vacío (o solo con espacios, o sin la coma) no vacía ni borra el contacto. | Hecho (comprobado: Alicia se conserva). El motivo «falta el nombre» en el informe es Propuesta. |
| Un archivo con solo la cabecera o de 0 bytes no modifica la agenda. Tampoco un error de archivo. | Hecho (solo cabecera y 0 bytes); Propuesta (errores de archivo) |
| Ninguna fila borra contactos, ni por falta de datos ni por ningún otro motivo. | Hecho (el código no elimina claves); lo exige el criterio de aceptación (apartado 9) |

## 2. Errores

### 2.1 Errores de archivo: se detiene antes de tocar la agenda

La columna «Especificado» de 2.1 y 2.2 tiene estado **Propuesta**, salvo que se indique otra cosa.

| Situación | Hoy (Hecho) | Especificado |
|---|---|---|
| El archivo no existe o no se puede leer | Error de Python con traza | `ARCHIVO`: mensaje claro. La agenda no cambia. |
| No está en UTF-8 (por ejemplo, Latin-1) | `UnicodeDecodeError` con traza. En un archivo grande, antes de la traza ya se han informado filas como `CREADA`. | `CODIFICACION`: mensaje claro, sin informes de fila parciales. La agenda no cambia. |
| Archivo de 0 bytes, sin cabecera | No informa nada y la agenda no cambia | `VACIO`: «archivo sin cabecera». La agenda no cambia. **Pendiente:** ¿es un error o se acepta como lote vacío? |
| Cabecera incorrecta (`correo,nombre`, separador `;`) | Todas las filas salen `INCOMPLETA` | `ESQUEMA`: dice qué columnas faltan. No se procesa ninguna fila. |
| CSV con BOM | Todas las filas salen `INCOMPLETA`, porque la cabecera se lee como `\ufeffemail` | Se lee correctamente (ver 1.1). |
| `agenda.json` no existe o no es JSON válido | Error de Python con traza | `AGENDA`: mensaje claro. No se importa nada. |
| `agenda.json` es JSON válido pero no un objeto (por ejemplo, `[]`) | `TypeError` con traza | `AGENDA`: «la agenda debe ser un objeto correo → nombre». |
| Faltan argumentos en la línea de órdenes | `IndexError` con traza | `USO`: indica cómo se llama al programa. |

### 2.2 Errores de fila: se informa y se sigue con la siguiente

| Situación | Hoy (Hecho) | Especificado |
|---|---|---|
| Correo vacío o solo con espacios | `INCOMPLETA` | `INCOMPLETA: falta el correo` |
| Nombre vacío o solo con espacios | `INCOMPLETA` | `INCOMPLETA: falta el nombre` |
| Ambos vacíos (`,`) | `INCOMPLETA` | `INCOMPLETA: fila vacía` |
| Fila con menos campos (`correo` sin coma) | `INCOMPLETA` | `INCOMPLETA: falta el nombre` |
| Línea totalmente en blanco | Se salta sin informar, y la fila siguiente sale con un número menos del que tiene en el archivo | Se salta sin informar, pero las demás filas conservan su número de línea real. |
| Correo sin formato válido o con espacios internos | `CREADA` | `INCOMPLETA: correo no válido` (si Producto lo confirma). |
| Campo entre comillas con salto de línea | Se acepta y la numeración posterior se desplaza | Se acepta. Las filas conservan el número de la línea donde empiezan. |

Ninguna fila con error modifica la agenda.

## 3. Política de actualización

| Regla | Estado |
|---|---|
| El identificador es el correo normalizado: `PEDIDOS@example.test` y `pedidos@example.test` son el mismo contacto. | Decidido; implícito en `comprobar.py` |
| Si el correo ya existe en la agenda, se conserva el contacto existente y la fila sale `DUPLICADA`. | Decidido **solo en el caso ficticio** (LEEME.txt, paso 3). En un caso real está pendiente de Producto, y el contrato no presupone conservar ni sobrescribir. |
| Si dos filas del mismo lote tienen el mismo correo, gana la primera y la segunda sale `DUPLICADA`. | Hecho; **pendiente de confirmar** |
| Un `DUPLICADA` con un nombre distinto del guardado indica el nombre que se descarta: `DUPLICADA: se conserva «Alicia», se descarta «Nombre del CSV»`. | Propuesta |
| Nunca se borran contactos. Ni la falta de datos en una fila ni la ausencia de un contacto en el lote provocan una eliminación. | Hecho; lo exige el criterio de aceptación (apartado 9) |
| Las claves de la agenda se comparan normalizadas igual que el correo del CSV. Hoy una clave `PEDIDOS@…` en la agenda no coincide con el correo del CSV y se crea un segundo contacto. | Propuesta |
| Las filas válidas se aplican aunque otras filas tengan errores. Un error de archivo, en cambio, no aplica nada. | Hecho (filas); Propuesta (archivo) |

## 4. Repetición sin nuevos efectos (idempotencia)

Si se importa dos veces el mismo archivo sobre la agenda que dejó la primera pasada:

1. La agenda queda **idéntica**: mismas claves y mismos valores. Una vez se guarde en disco, idéntica byte a byte.
2. Ninguna fila sale `CREADA`. Las filas creadas en la primera pasada salen `DUPLICADA`, y las filas con error repiten el mismo error.
3. Repetir un archivo con solo la cabecera no informa ninguna fila y no cambia la agenda. Un archivo de 0 bytes da el mismo resultado en las dos pasadas: `VACIO` o ninguna fila, según la decisión 1 del apartado 6.

**Cómo se comprueba:**
- **Hoy, en memoria:** `comprobar.py` compara `segunda == primera` y el informe esperado `DUPLICADA, DUPLICADA, INCOMPLETA`.
- **Cuando se guarde en disco:** `agenda.json` debe quedar idéntico byte a byte entre la primera pasada y la segunda. El método de comparación es libre.

## 5. Casos de aceptación

Agenda de partida: la de `revisado/agenda.json`, con `pedidos@example.test` (Alicia) y `soporte@example.test` (Equipo de soporte).

| # | Entrada | Resultado esperado | Cubierto hoy |
|---|---|---|---|
| 1 | `lote.csv` del ejercicio | `DUPLICADA`, `CREADA`, `INCOMPLETA`. Solo se añade Ángela. Alicia y `soporte@example.test`, que no aparece en el lote, se conservan. | Sí (`comprobar.py`) |
| 2 | El mismo lote por segunda vez | `DUPLICADA`, `DUPLICADA`, `INCOMPLETA`. La agenda no cambia. | Sí |
| 3 | `vacio.csv` (solo cabecera) | Ninguna fila. La agenda no cambia. | Sí |
| 4 | Archivo de 0 bytes | Según la decisión pendiente: `VACIO` o ninguna fila. La agenda no cambia. | No |
| 5 | Fila `   ,   ` | `INCOMPLETA: fila vacía` | No |
| 6 | Fila con correo y sin nombre | `INCOMPLETA: falta el nombre` | No |
| 7 | Nombre «Ángela» en NFD | Se guarda «Ángela» en NFC | No |
| 8 | Nombre con ñ y diéresis (`Begoña Güell`) | Se guarda íntegro | No |
| 9 | CSV con BOM | Se lee como sin BOM | No |
| 10 | Archivo en Latin-1 | `CODIFICACION`. La agenda no cambia. | No |
| 11 | Cabecera `correo,nombre` | `ESQUEMA`. La agenda no cambia. | No |
| 12 | Línea en blanco entre filas | Las filas conservan su número de línea real | No |
| 13 | El mismo correo dos veces en el lote | La primera `CREADA` y la segunda `DUPLICADA` | No |
| 14 | `no-es-correo,Ana` | `INCOMPLETA: correo no válido` | No |
| 15 | Cabecera `Email,Nombre` | Se lee como `email,nombre` | No |
| 16 | Agenda con la clave `PEDIDOS@example.test` y una fila `pedidos@example.test` | `DUPLICADA`. No se crea un segundo contacto. | No |
| 17 | `agenda.json` con `[]` | `AGENDA`. No se importa nada. | No |
| 18 | Nombre `"Ana María"` entre comillas y partido en dos líneas | La fila siguiente conserva su número de línea real | No |
| 19 | `pedidos@example.test` con el nombre vacío, solo con espacios o sin la coma | `INCOMPLETA: falta el nombre`. Alicia se conserva. | No. Comprobado a mano: hoy sale `INCOMPLETA` sin motivo y Alicia se conserva. |
| 21 | `nuevo@example.invalid,` seguida de `nuevo@example.invalid,Ana` | `INCOMPLETA: falta el nombre` y después `CREADA` | No (comprobado a mano: es lo que pasa hoy) |
| 22 | `no-es-correo,` (correo no válido y sin nombre) | `INCOMPLETA: correo no válido` | No |
| 20 | Lote con un solo contacto nuevo | `CREADA`. Todos los contactos anteriores se conservan. | Parcial (caso 1) |

## 6. Qué tiene que confirmar Producto

1. Si un archivo de 0 bytes es un error o un lote vacío válido.
2. Si se valida el formato del correo y con qué regla mínima.
3. Si, cuando el mismo correo aparece dos veces en el lote, gana la primera fila.
4. Si el informe de un duplicado debe mostrar el nombre descartado.
5. Si los nombres se normalizan a NFC.
6. Si un error de archivo detiene el lote entero. La propuesta es que sí.
7. Si una cabecera en mayúsculas se acepta.
8. Si el correo también se normaliza a NFC y si los espacios internos lo invalidan.
9. Si las claves de una agenda ya existente se normalizan al compararlas.
10. **En un caso real**, qué se hace cuando el correo ya existe: conservar el contacto (como en el caso ficticio), sobrescribirlo o aplicar otra regla. De esta respuesta dependen el efecto de `DUPLICADA` (1.4) y la segunda garantía de 1.5.

## 7. Fuera de alcance

Fusionar nombres, borrar contactos, importar otros campos (teléfono y demás), y deshacer una importación. Sobrescribir nombres solo entra en el alcance si Producto lo decide (pregunta 10).

## 8. Segunda lectura

La hizo un revisor independiente. Solo usó este documento, `revisado/` y LEEME.txt, y comprobó cada «Hecho» ejecutando el importador sobre CSV de prueba en una carpeta temporal. Veredicto: **corregir**.

- **Confirmó** todos los comportamientos marcados como «Hecho» y la columna «Cubierto hoy»: `comprobar.py` solo cubre los casos 1, 2 y 3.
- **Objeciones, todas ya corregidas en este documento:**
  1. «Quitar espacios» solo quita los exteriores.
  2. Con Latin-1 se pueden informar filas antes de que el programa falle.
  3. La salida impresa son líneas `correo: nombre`, no un JSON.
  4. La agenda de partida omitía `soporte@example.test`.
  5. «Exactamente `email` y `nombre`» chocaba con «las columnas extra se ignoran».
  6. El apartado 4.3 daba por cerrado el caso del archivo de 0 bytes, que sigue pendiente.
  7. La columna «Especificado» no indicaba su estado.
  8. Faltaban casos: cabecera en mayúsculas, claves de la agenda sin normalizar, agenda que no es un objeto, campos con salto de línea, espacios internos en el correo, NFC en el correo y argumentos ausentes.
  9. Dos puntos dictaban implementación: la escritura atómica y el hash. Ahora describen el comportamiento esperado.
- **Resultado tras corregir:** especificación lista para que Producto responda las preguntas del apartado 6 antes de proponer implementación. Eran 9; la pregunta 10 se añadió en la revisión del apartado 10.

## 9. Criterio sectorial de aceptación

> El contrato decide explícitamente cómo informar cada fila y qué queda sin modificar. No presupone una política de sobrescritura ni elimina registros por ausencia de datos.

| Requisito | ¿Se cumple? | Dónde |
|---|---|---|
| Decide explícitamente cómo informar cada fila | **En estructura, sí:** cada fila tiene un estado, un orden de evaluación, un motivo único y un formato; están definidos las líneas en blanco y los errores de archivo. **En decisión, todavía no:** el motivo, el formato del duplicado, el tratamiento de los errores de archivo y la validación del correo son propuestas pendientes de Producto (preguntas 1-4 y 6). | 1.3, 1.4, 2.1, 2.2 |
| Decide qué queda sin modificar | **Sí.** Hay una lista de garantías y cada estado tiene su efecto. La garantía de no cambiar nombres solo está decidida para el caso ficticio. | 1.4, 1.5 |
| No presupone una política de sobrescritura | **Sí, tras la corrección.** El efecto de `DUPLICADA` y la garantía sobre los nombres quedan limitados al caso ficticio. Para un caso real están pendientes (pregunta 10), y no existe `ACTUALIZADA` sin una decisión explícita. | 1.4, 1.5, 3, 6 |
| No elimina registros por ausencia de datos | **Sí.** Una fila sin nombre no vacía el contacto, un contacto que falta en el lote no se borra y un archivo vacío no cambia nada. | 1.5, 3, casos 1, 3, 19 y 20 |

**Resultado:**
- **La especificación cumple el criterio en estructura.** Cada fila y cada efecto están definidos, sin presuponer sobrescritura ni borrado. No podrá aceptarse como contrato cerrado hasta que Producto responda las preguntas del apartado 6, en especial la 10.
- **El código actual, `revisado/importar.py`:**
  - No sobrescribe y no borra, pero también es porque no guarda la agenda en disco: «no modifica» se cumple sin mérito.
  - No da el motivo de `INCOMPLETA`.
  - Desplaza la numeración con líneas en blanco o campos con salto de línea.
  - Informa filas antes de fallar con un archivo en Latin-1.
  - Solo 3 de los 22 casos están automatizados.

## 10. Segunda lectura de los apartados 1.4, 1.5 y 9

La hizo un revisor independiente, que solo usó este documento, `revisado/` y LEEME.txt, y comprobó ejecutando el importador. Veredicto: **corregir**.

- **Confirmó:** `INCOMPLETA` se evalúa antes que el duplicado; los contactos ausentes del lote se conservan; un archivo con solo la cabecera o de 0 bytes no cambia nada; el código no borra; y el caso 19 (Alicia se conserva).
- **Objeciones, todas ya corregidas en este documento:**
  1. 1.4 y 1.5 imponían conservar sin limitarlo al caso ficticio, así que el documento sí presuponía una política. Ahora queda limitado al caso ficticio y se añade la pregunta 10.
  2. El estado «Hecho» se mezclaba con propuestas: el motivo de `INCOMPLETA` y la validación del correo. Ahora están separados.
  3. Faltaba decidir el orden en un lote con `x,` seguida de `x,Nuevo`, y el motivo cuando hay dos fallos a la vez. Ahora el orden de evaluación y el motivo único están definidos, y se añaden los casos 21 y 22.
  4. El párrafo inicial de 1.4 no tenía estado. Ahora es Propuesta y menciona el caso Latin-1.
  5. En 1.4, el duplicado figuraba como «Decidido» aunque el caso dentro del lote y el formato siguen abiertos. Ahora se distingue.
  6. La regla «Nunca se borran» decía «Decidido» sin base en LEEME. Ahora se apoya en el criterio de aceptación.
  7. El apartado 7 dejaba fuera de alcance «actualizar nombres» mientras la sobrescritura seguía abierta. Ahora es coherente.
  8. El apartado 9 exageraba el cumplimiento y no decía que el código no guarda la agenda. Ahora está matizado.
