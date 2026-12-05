# Registro de pruebas · Importación de contactos (escenario ficticio)

Práctica de «Lleva el método a tu trabajo» (`README.md:46-52`, `transferencia.txt`). Se aplica el mismo método que en la imprenta: ejecutar casos, anotar la evidencia y corregir solo lo que contradice la conducta esperada.

Todos los datos son ficticios. Los correos usan el dominio reservado `example.invalid`.

## Qué se ha probado

`importar.py` es un importador creado para esta práctica: no existía otro en el proyecto. Sus reglas:

- Lee un lote CSV con columnas `nombre`, `email` y `telefono`.
- `nombre` y `email` son obligatorios. Una fila incompleta se rechaza y el resto del lote sigue.
- El email identifica al contacto, sin distinguir mayúsculas. Un email que ya está en la base se omite.
- Solo añade filas al final de `contactos.csv`. Nunca modifica ni borra contactos existentes.

Para reproducir, desde esta carpeta y con la base vacía (borra antes `contactos.csv` si existe):

```
python importar.py caso_acento.csv
python importar.py caso_incompleto.csv
python importar.py caso_repetido.csv
python importar.py caso_acento_bom.csv
python importar.py caso_acento_ansi.csv
```

## Resultados por caso (versión corregida)

Se ejecutaron en este orden sobre la misma base. La huella es el inicio del SHA256 de `contactos.csv` después de cada caso.

| Caso | Lote | Qué se informa | Qué cambia | Qué queda intacto | Salida |
|---|---|---|---|---|---|
| Válido con acento | `caso_acento.csv` | `ACEPTADO fila 2: José Núñez Peña` | La base pasa de 0 a 1 contacto. Los acentos se guardan bien. | Nada que proteger (base vacía) | 0, huella `403A5B640E77` |
| Incompleto | `caso_incompleto.csv` | `RECHAZADO fila 2: falta email` y `ACEPTADO fila 3: Luis Gómez` | Entra solo Luis Gómez: de 1 a 2 contactos | José Núñez; Ana Pérez no entra | 0, huella `4603E09A0474` |
| Repetido (reenvío con duplicado) | `caso_repetido.csv` | `DUPLICADO` en las filas 2 y 3, también la escrita en mayúsculas | Nada: sigue con 2 contactos | Toda la base, misma huella | 0, huella `4603E09A0474` |
| Acento, guardado por Excel como «CSV UTF-8» (con BOM) | `caso_acento_bom.csv` | Contra la base: `DUPLICADO fila 2`. Contra una base vacía: `ACEPTADO fila 2: José Núñez Peña` | Nada en la base real | Toda la base, misma huella | 0 |
| Acento, guardado como ANSI (cp1252) | `caso_acento_ansi.csv` | `LOTE RECHAZADO: … no está en UTF-8 (byte 0xe9 en la posición 25). Guárdalo como «CSV UTF-8». No se ha importado nada.` | Nada | Toda la base, misma huella | 2 |

Base final:

```
nombre,email,telefono
José Núñez Peña,jose.nunez@example.invalid,600000001
Luis Gómez,luis.gomez@example.invalid,600000003
```

## Correcciones

La primera versión pasó los tres casos básicos. Las variantes de codificación del contacto con acento, que son lo habitual cuando un CSV sale de Excel en Windows, sacaron dos defectos. Un tercero era de presentación.

| Id | Caso que lo reveló | Antes (versión 1) | Corrección | Después |
|---|---|---|---|---|
| C1 | Acento con BOM | `RECHAZADO fila 2: falta nombre`. Un contacto válido se rechazaba con un motivo falso, porque el BOM se pegaba al nombre de la columna. | Leer el lote con `utf-8-sig` (`importar.py`, función `leer_lote`) | `ACEPTADO` |
| C2 | Acento en ANSI | Traceback de `UnicodeDecodeError` y salida 1. La base no cambiaba, pero el mensaje no servía al usuario. | Capturar el error y rechazar el lote entero con un mensaje claro y salida 2 (`LoteIlegible`) | `LOTE RECHAZADO: …` |
| C3 | Incompleto | El informe mostraba la fila 3 antes que la fila 2 (primero los aceptados, luego los rechazados). | Un solo informe en el orden de las filas | Fila 2 y después fila 3 |

En C2 se eligió rechazar el lote y no adivinar la codificación. Convertirlo como cp1252 sin avisar podría guardar nombres mal escritos si el archivo estuviera en otra codificación.

Ninguna corrección cambió el resultado de los casos acento, incompleto y repetido: la base final y las huellas coinciden en las dos versiones.

## Resultados aceptados y correcciones

| Caso | Ejecuciones hasta aceptarlo | Correcciones | Tiempo |
|---|---|---|---|
| Válido con acento (UTF-8) | 1 | — | Sin medir |
| Válido con acento (BOM) | 2 | C1 | Sin medir |
| Válido con acento (ANSI) | 2 | C2 | Sin medir |
| Incompleto | 2 | C3 (solo presentación) | Sin medir |
| Repetido | 1 | — | Sin medir |

**Tiempo: sin medir.** No se cronometró el trabajo. Si se va a comparar con otro método, hay que medirlo en la próxima ronda.

**Comparación de métodos: no se hizo.** Solo se probó un método, así que no se prepararon dos lotes equivalentes.

## Preguntas de incorporación

Cinco preguntas para quien se incorpore al importador. Cada una se responde con referencias a `importar.py` o se marca como **duda pendiente**.

### 1. ¿Cómo lo ejecuto y dónde se guardan los contactos?

`python importar.py LOTE.csv [--base RUTA]` (`importar.py:79-83`). Si no se indica `--base`, la base es `contactos.csv` en la **carpeta desde la que se ejecuta**, no en la del script (`importar.py:82`). Si no existe, se crea con cabecera al importar el primer contacto (`importar.py:67-71`).

**Duda pendiente:** si la base debe tener una ruta fija. Hoy, ejecutar desde otra carpeta crea una base nueva y vacía sin avisar.

### 2. ¿Qué pasa con una fila incompleta?

Los campos obligatorios son `nombre` y `email` (`importar.py:13`). Si falta alguno, la fila se marca `RECHAZADO` con el campo que falta y se sigue con la siguiente (`importar.py:53-56`). El resto del lote se importa. Los espacios se recortan antes de comprobarlo (`importar.py:52`), así que un campo con solo espacios cuenta como vacío.

**Duda pendiente:** si un lote con filas rechazadas debe importarse en parte, como ahora, o rechazarse entero. Ahora termina con salida 0, igual que un lote sin errores.

### 3. ¿Cómo se detectan los duplicados?

Por email, sin espacios y en minúsculas (`clave`, `importar.py:16-17`). Se cargan los emails de la base (`importar.py:47`) y cada fila aceptada se añade al conjunto (`importar.py:62`). Así se detectan tanto los emails que ya estaban en la base como los repetidos dentro del mismo lote (`importar.py:57-61`). Un duplicado se omite y no actualiza los datos existentes.

**Duda pendiente:** la misma persona con dos emails distintos entra dos veces. Tampoco está decidido si un duplicado con un teléfono nuevo debería actualizar el contacto.

### 4. ¿Qué codificaciones acepta?

- **Lote:** se lee con `utf-8-sig`, que admite UTF-8 con y sin BOM (`leer_lote`, `importar.py:31-36`). Si no es UTF-8, se rechaza entero con salida 2 (`importar.py:37-41` y `importar.py:87-89`).
- **Base:** se lee con `utf-8` (`leer_base`, `importar.py:23`) y se escribe en UTF-8 sin BOM (`importar.py:68`).

Se comprobó aparte que una base guardada de nuevo con BOM sigue funcionando.

**Duda pendiente:** si alguien abre `contactos.csv` en Excel y lo guarda como ANSI, el importador falla con un traceback de `UnicodeDecodeError` y salida 1. La base no se toca, pero el mensaje no sirve. `leer_base` no tiene la protección que C2 añadió a `leer_lote`. Comprobado; no corregido.

### 5. ¿Qué garantiza que los contactos existentes queden intactos?

- El lote se lee entero antes de tocar la base (`importar.py:45`), así que un lote ilegible no escribe nada.
- La base solo se abre para añadir al final (`"a"`, `importar.py:68`) y solo si hay contactos nuevos (`importar.py:66`).
- Ninguna línea reescribe ni borra contactos.

Las huellas SHA256 de la tabla de resultados lo confirman en los casos repetido, BOM y ANSI.

**Duda pendiente:** no hay bloqueo ni escritura atómica. Dos importaciones a la vez podrían meter el mismo contacto dos veces, y un corte durante la escritura podría dejar una fila a medias. Sin probar.

## Dudas pendientes

- **Código de salida con filas rechazadas.** Un lote con filas incompletas termina con 0, igual que uno perfecto. Un proceso automático no lo detectaría. Falta decidir si debe devolver otro código.
- **Mensaje del duplicado dentro del mismo lote.** Si un email se repite dentro de un lote nuevo, la segunda fila se omite correctamente, pero el mensaje dice «ya existe», aunque no estaba en la base antes del lote. Comprobado aparte; no se ha corregido.
- **Base guardada en ANSI.** El importador falla con un traceback (pregunta 4). Comprobado; no corregido.
- **Ruta de la base.** Depende de la carpeta desde la que se ejecuta (pregunta 1).
- **Importaciones simultáneas.** No hay bloqueo (pregunta 5). Sin probar.
- **Abrir la base con Excel.** `contactos.csv` se guarda en UTF-8 sin BOM. Es probable que Excel muestre mal los acentos al abrirlo directamente. Sin verificar.
- **Formato del email.** No se valida: `sin-arroba` se aceptaría como email. Sin probar.
- **Pruebas automáticas.** No hay. Los casos se comprobaron a mano.
