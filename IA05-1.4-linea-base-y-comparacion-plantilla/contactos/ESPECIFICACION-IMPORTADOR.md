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
- **Resumen final:** total de filas leídas y número de filas por estado (Propuesta).

## 2. Errores

### 2.1 Errores de archivo: se detiene antes de tocar la agenda

La columna «Especificado» de 2.1 y 2.2 tiene estado **Propuesta**, salvo que se indique otra cosa.

| Situación | Hoy (Hecho) | Especificado |
|---|---|---|
| El archivo no existe o no se puede leer | Error de Python con traza | `ARCHIVO`: mensaje claro. La agenda no cambia. |
| No está en UTF-8 (por ejemplo, Latin-1) | `UnicodeDecodeError` con traza. En un archivo grande, antes de la traza ya se han informado filas como `CREADA`. | `CODIFICACION`: mensaje claro, sin informes de fila parciales. La agenda no cambia. |
| Archivo de 0 bytes, sin cabecera | No informa nada y la agenda no cambia | `VACIO`: «archivo sin cabecera». La agenda no cambia. **Pendiente:** ¿es un error o se acepta como lote vacío? |
| Cabecera incorrecta (`correo,nombre`, separador `;`) | Todas las filas salen `INCOMPLETA` | `ESQUEMA`: dice qué columnas faltan. No se procesa ninguna fila. |
| CSV con BOM | Todas las filas salen `INCOMPLETA`, porque la cabecera se lee como `﻿email` | Se lee correctamente (ver 1.1). |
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
| Si el correo ya existe en la agenda, se conserva el contacto existente y la fila sale `DUPLICADA`. | Decidido |
| Si dos filas del mismo lote tienen el mismo correo, gana la primera y la segunda sale `DUPLICADA`. | Hecho; **pendiente de confirmar** |
| Un `DUPLICADA` con un nombre distinto del guardado indica el nombre que se descarta: `DUPLICADA: se conserva «Alicia», se descarta «Nombre del CSV»`. | Propuesta |
| Nunca se borran contactos ni se modifican nombres existentes. | Decidido |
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
| 1 | `lote.csv` del ejercicio | `DUPLICADA`, `CREADA`, `INCOMPLETA`. Solo se añade Ángela. | Sí (`comprobar.py`) |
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

## 7. Fuera de alcance

Fusionar o actualizar nombres, borrar contactos, importar otros campos (teléfono y demás), y deshacer una importación.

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
- **Resultado tras corregir:** especificación lista para que Producto responda las 9 preguntas del apartado 6 antes de proponer implementación.
