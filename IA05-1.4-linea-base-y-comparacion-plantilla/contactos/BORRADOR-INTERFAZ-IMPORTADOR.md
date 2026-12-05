# Borrador · Convertir una petición en interfaz · Importador de contactos

Plantilla: «PLANTILLAS.md» (fichas 1 y 2). Este borrador especifica la interfaz y **no propone implementación**.

**Fuentes**

| Clave | Fuente |
|---|---|
| **[P]** | Petición de práctica: «importar contactos desde un archivo. Se conocen campos obligatorios y formatos, pero no está definido qué hacer ante duplicados o filas incompletas». |
| **[E]** | `ENCARGO.txt` |
| **[L]** | `inicial/lote.csv` |
| **[A]** | `inicial/agenda.json` |
| **[V]** | `inicial/vacio.csv` |

Marca de dato ausente: **⚠ FALTA**. Indica algo que ninguna fuente dice y que alguien tiene que decidir o aportar.

## 1. Delimita el encargo

| Afirmación | Fuente | Estado | Efecto si cambia |
|---|---|---|---|
| Se importan contactos desde un archivo. | [P] | Hecho | — |
| El archivo es un CSV con cabecera `email,nombre`. | [L] línea 1, [V] línea 1 | Hecho de la muestra | Cambia el esquema de entrada. |
| Los dos campos son obligatorios. | [P] dice que «se conocen campos obligatorios», pero no los nombra. [L] solo tiene esos dos. | Inferencia | Si `nombre` fuera opcional, una fila sin nombre no sería incompleta. |
| Formato del correo (qué es un correo válido) | [P] dice que los formatos «se conocen», pero no los da. | **⚠ FALTA** | Decide qué filas son incompletas por formato. |
| Codificación del archivo | No consta. [L] está en UTF-8: «Ángela» en la línea 3 son los bytes `c3 81`. | Hecho de la muestra; **⚠ FALTA** como regla | Sin UTF-8, las tildes se corrompen o el archivo no se lee. |
| La agenda guarda un nombre por correo. | [A]: objeto `correo: nombre` | Hecho | Cambia el esquema de salida. |
| La primera fila del lote coincide con un contacto existente, pero solo si el correo no distingue mayúsculas: `PEDIDOS@…` frente a `pedidos@…`. | [L] línea 2, [A] línea 2 | Hecho | Decide si esa fila es un duplicado. |
| El correo, sin distinguir mayúsculas, identifica al contacto. | Ninguna | **⚠ FALTA**: criterio por validar | Define qué es un duplicado. |
| **Qué hacer ante un duplicado** | [P]: «no está definido» | **⚠ FALTA**: decisión de producto | Cambia qué se escribe en la agenda. |
| **Qué hacer ante una fila incompleta** | [P]: «no está definido» | **⚠ FALTA**: decisión de producto | Decide si se rechaza, se retiene o se completa. |
| Quién decide sobre los duplicados | [E] pide identificarlo, pero ninguna fuente lo nombra. | **⚠ FALTA**. Se propone Producto. | — |

**Objetivo**
Incorporar a la agenda los contactos nuevos y válidos de un archivo. Cada fila debe dar un resultado, sin perder ni alterar los contactos que ya existen mientras no haya una política aprobada. [P] [E]

**Quién decide**
Producto: la política de duplicados, la de filas incompletas, el identificador y el formato del correo. ⚠ FALTA quién, con nombre o cargo.

**Decisiones excluidas de este borrador**
- La política de duplicados (conservar, sobrescribir, fusionar u otra).
- Qué se hace con una fila incompleta, más allá de no aplicarla.
- Validar el formato del correo.
- Cualquier implementación.

**Campos de entrada y salida por fila**
- **Entrada:**
  - `email`: texto. Se comparan sin espacios exteriores; ⚠ FALTA si se distinguen mayúsculas.
  - `nombre`: texto UTF-8 que se conserva **íntegro**, con tildes, ñ y mayúsculas.
- **Salida por fila:** `Fila N: ESTADO: motivo`. `N` es la línea física del archivo; la cabecera es la línea 1.

## 2. Contrato de la interfaz

### 2.1 Cómo se informa cada fila

Cada fila de datos produce **exactamente una** línea de informe y **un único** efecto. Las filas se evalúan en este orden y se aplica el primer estado que corresponda.

| Estado | Cuándo | Efecto en la agenda | Fuente |
|---|---|---|---|
| `INCOMPLETA: falta <campo>` | Falta `email` o `nombre`, o solo tiene espacios. | **Ninguno.** La fila queda en el informe con sus valores originales, en espera de la política de incompletas. | [P], [E], [L] línea 4 |
| `DUPLICADA: pendiente de política` | El correo coincide con un contacto existente o con una fila anterior del mismo lote. | **Ninguno.** El contacto existente no se toca y la fila queda en el informe con el nombre recibido, en espera de la política de duplicados. | [P], [L] línea 2, [A] línea 2 |
| `CREADA` | Correo nuevo y nombre presente. | Añade `correo: nombre`. | [P] |

«Ninguno» **no es una política de conservar**: es no aplicar mientras falta la decisión. Cuando Producto decida, la fila retenida en el informe permite aplicar la política sin volver a pedir el archivo.

Errores de archivo, que paran la importación sin informar ninguna fila y sin cambiar la agenda:
- archivo que no se puede leer;
- archivo que no está en UTF-8 (⚠ FALTA la regla de codificación);
- cabecera sin `email` o sin `nombre`.

### 2.2 Qué queda sin modificar

| Garantía | Fuente |
|---|---|
| Ningún contacto existente cambia hasta que haya una política de duplicados aprobada. | [P] «no está definido» |
| Ningún contacto se elimina: ni por una fila incompleta, ni por estar ausente del lote, ni por un archivo vacío. La importación solo puede **añadir**. | [P] (solo pide importar), [A] |
| Una fila incompleta no modifica nada, aunque su correo exista en la agenda. Un nombre vacío **no** vacía el contacto. | [P], [L] línea 4 |
| Un archivo con solo la cabecera no informa ninguna fila y no cambia la agenda. | [V] |
| Un archivo de 0 bytes no cambia la agenda. ⚠ FALTA decidir si se informa como error o como lote vacío. | — |

### 2.3 Repetir la misma importación sin nuevos efectos

1. Una segunda pasada del mismo archivo sobre la agenda resultante deja la agenda **idéntica**. Ninguna fila sale `CREADA`: las que se crearon salen `DUPLICADA` y las incompletas repiten el mismo motivo.
2. **Requisito para la política que se apruebe:** debe ser idempotente. Por ejemplo, «sobrescribir con el mismo valor» lo es; «añadir una segunda entrada por cada duplicado» no lo es y habría que descartarla.
3. Cómo se comprueba: comparar la agenda después de la primera pasada y después de la segunda, y el informe de las dos.

## 3. Contrasta la propuesta (ficha 2)

| Caso | Entrada | Comportamiento esperado | Fuente |
|---|---|---|---|
| Duplicado | [L] línea 2 frente a [A] `pedidos@example.test` | `DUPLICADA: pendiente de política`. Alicia sin cambios. «Nombre del CSV» queda en el informe. | [P], [L], [A] |
| Alta con tilde | [L] línea 3 | `CREADA`. Se guarda «Ángela» íntegro: bytes `c3 81` + `ngela`. | [L] |
| Fila incompleta | [L] línea 4 (`,Sin correo`) | `INCOMPLETA: falta email`. La agenda no cambia. | [P], [L] |
| Correo existente sin nombre | `pedidos@example.test,` (variante) | `INCOMPLETA: falta nombre`. Alicia **no** se vacía. | [P] |
| Archivo con solo la cabecera | [V] | Ninguna fila. La agenda no cambia. | [V] |
| Archivo de 0 bytes | (variante) | La agenda no cambia. ⚠ FALTA cómo se informa. | — |
| Segunda pasada | El mismo [L] otra vez | `DUPLICADA`, `DUPLICADA`, `INCOMPLETA`. La agenda es idéntica a la de la primera pasada. | [P] |
| Conjunto | La agenda antes y después | Solo se añade `ventas@example.test`. Alicia y `soporte@example.test` siguen igual. | [A] |

**Datos que faltan (⚠), resumen**

1. La política de duplicados, que además debe ser idempotente.
2. La política de filas incompletas.
3. Si el correo distingue mayúsculas.
4. El formato válido del correo.
5. La codificación obligatoria del archivo.
6. Cómo se informa un archivo de 0 bytes.
7. Quién decide, con nombre o cargo.

## 4. ¿Cumple el criterio?

> El contrato decide explícitamente cómo informar cada fila y qué queda sin modificar. No presupone una política de sobrescritura ni elimina registros por ausencia de datos.

| Requisito | Evidencia en el borrador | ¿Cumple? |
|---|---|---|
| Decide explícitamente cómo informar cada fila | 2.1: tres estados, un orden de evaluación, un formato con motivo, una línea por fila y los errores de archivo. | **Sí** |
| Decide qué queda sin modificar | 2.2: garantías sobre los contactos existentes, los eliminados, las filas incompletas y los archivos vacíos. 2.1: efecto «Ninguno» para `DUPLICADA` e `INCOMPLETA`. | **Sí** |
| No presupone una política de sobrescritura | Un duplicado se retiene «pendiente de política», sin conservarlo ni sobrescribirlo de forma definitiva. La política figura como ⚠ FALTA. 2.3 solo le exige ser idempotente. | **Sí** |
| No elimina registros por ausencia de datos | 2.2: la importación solo añade. Un nombre vacío no vacía el contacto. Un contacto ausente del lote y un archivo vacío no borran nada. | **Sí** |

**Decisión:** el borrador **cumple** el criterio. Sirve como contrato de interfaz para pedir a Producto las decisiones marcadas con ⚠. **No autoriza** implementar ni importar datos reales hasta que estén resueltas al menos las tres primeras: la política de duplicados, la de filas incompletas y el identificador.
