# Mapa del proyecto: plazo y recargo

Análisis de lectura del programa de presupuestos de la imprenta. No se ha modificado ningún archivo del programa.

## Resumen

- Entrada: `app.py:7-9`. Si se omite `--plazo`, llega `None`.
- Cálculo: `presupuesto.py:2-5`. El plazo ausente usa «urgente».
- Dependencia: `lote.py:1,5`. El lote llama al mismo cálculo.
- Evidencia: 100 copias → 50 EUR normal / 70 EUR sin plazo.
- Riesgo: cambiar el valor por defecto afecta a ambas entradas.
- Pruebas: `python -m unittest -v` (normal y plazo ausente).
- Pendiente: negocio decide si corresponde el recargo de 20 EUR.

## Flujo

1. **Entrada.** `app.py:5-8` lee `copias` (entero, obligatorio) y `--plazo` (opcional, `normal` o `urgente`). Sin `--plazo`, el valor es `None`. `lote.py:3` usa un diccionario fijo de pedidos: `A-01` con `(100, "normal")` y `A-02` con `(100, None)`.
2. **Llamada.** `app.py:9` y `lote.py:5` llaman a `presupuesto.calcular(copias, plazo)`. Las dos llamadas están en código de módulo, no dentro de una función.
3. **Plazo por defecto.** `presupuesto.py:2` cambia un plazo vacío (`None` o cadena vacía) por `"urgente"`.
4. **Base.** `presupuesto.py:3` calcula `copias * 50` céntimos.
5. **Recargo.** `presupuesto.py:5` suma 2000 céntimos (20 EUR) si el plazo es `"urgente"`.
6. **Salida.** `app.py:10` y `lote.py:6` imprimen `total / 100` en EUR.

Dependencias: solo `argparse` (librería estándar) y `presupuesto.calcular`.

## Entrada del plazo

El plazo llega a `calcular` por dos vías, y solo la primera lo valida.

### 1. Línea de comandos: `app.py`

- **Definición:** `app.py:7`, `parser.add_argument("--plazo", choices=("normal", "urgente"))`. Es opcional y no tiene `default`, así que sin la opción vale `None`.
- **Lectura:** `app.py:8`, `args = parser.parse_args()`.
- **Paso al cálculo:** `app.py:9`, `calcular(args.copias, args.plazo)`.
- **Validación:** la hace `argparse`. Solo admite `normal`, `urgente` o la ausencia de la opción.

| Orden | Resultado |
|---|---|
| `python app.py 100 --plazo normal` | 50.00 EUR |
| `python app.py 100 --plazo urgente` | 70.00 EUR |
| `python app.py 100` | 70.00 EUR (`None` pasa a ser urgente) |
| `python app.py 100 --plazo express` | Error de `argparse`, código de salida 2 |
| `python app.py 100 --plazo` (sin valor) | Error de `argparse`, código de salida 2 |

### 2. Lote: `lote.py`

- **Origen:** `lote.py:3`, valores fijos en el diccionario `pedidos`.
- **Paso al cálculo:** `lote.py:5`, `calcular(copias, plazo)`, desde el bucle de `lote.py:4`.
- **Validación:** ninguna. El valor llega tal cual a `calcular`.

### Tratamiento dentro de `calcular`

`presupuesto.py:2` y `presupuesto.py:4` deciden el recargo sin validar el valor:

| `plazo` recibido | Se trata como | Céntimos (100 copias) |
|---|---|---|
| `"normal"` | normal | 5000 |
| `"urgente"` | urgente | 7000 |
| `None` | urgente (`presupuesto.py:2`) | 7000 |
| `""` (cadena vacía) | urgente (`presupuesto.py:2`) | 7000 |
| `"Urgente"` (mayúscula) | normal: no coincide con `"urgente"` | 5000 |
| `"express"` (valor desconocido) | normal: no coincide con `"urgente"` | 5000 |

Los valores de esta tabla se obtuvieron llamando a `calcular` directamente.

## Referencias verificadas

Comprobadas línea a línea contra el código del commit `e4b0a98`, el último que modifica `app.py`, `presupuesto.py` y `lote.py`. Si alguno de esos archivos cambia, hay que volver a comprobarlas.

| Archivo:línea | Código en esa línea | Cómo se verificó |
|---|---|---|
| `app.py:3` | `from presupuesto import calcular` | Lectura |
| `app.py:7` | `parser.add_argument("--plazo", choices=("normal", "urgente"))` | Lectura y ejecución (`--plazo express` da error) |
| `app.py:8` | `args = parser.parse_args()` | Lectura |
| `app.py:9` | `total = calcular(args.copias, args.plazo)` | Lectura y ejecución (50.00 / 70.00 EUR) |
| `app.py:10` | `print(f"Presupuesto: {total / 100:.2f} EUR")` | Lectura y ejecución |
| `presupuesto.py:2` | `plazo = plazo or "urgente"` | Lectura, ejecución y prueba `test_plazo_ausente` |
| `presupuesto.py:3` | `base = copias * 50` | Lectura, ejecución y prueba `test_plazo_normal` |
| `presupuesto.py:4` | `if plazo == "urgente":` | Lectura y ejecución (`"Urgente"` da 5000) |
| `presupuesto.py:5` | `return base + 2000` | Lectura y ejecución (7000 céntimos) |
| `lote.py:1` | `from presupuesto import calcular` | Lectura |
| `lote.py:3` | `pedidos = {"A-01": (100, "normal"), "A-02": (100, None)}` | Lectura y ejecución |
| `lote.py:5` | `total = calcular(copias, plazo)` | Lectura y ejecución (A-01 50.00, A-02 70.00 EUR) |

Solo se leyeron estos tres archivos del programa.

## Riesgo

- **Principal: plazo ausente = urgente.** Si falta el plazo, se cobra el recargo de 20 EUR sin avisar. Afecta a la línea de comandos (`python app.py 100`) y al pedido `A-02` del lote.
- **Secundario: `calcular` no valida el plazo.** Solo `argparse` (`app.py:7`) filtra los valores. Desde `lote.py` o cualquier otro llamador, un valor mal escrito (`"Urgente"`, `"express"`) se cobra como normal sin avisar.
- **Secundario: no se validan las copias.** Se aceptan cero y números negativos: `python app.py -10 --plazo urgente` da 15.00 EUR.
- **Entorno:** la anotación `str | None` necesita Python 3.10 o superior. La ejecución funcionó, así que la versión instalada lo cumple.

## Evidencia

Ejecución manual:

```
> python app.py 100 --plazo normal
Presupuesto: 50.00 EUR
> python app.py 100
Presupuesto: 70.00 EUR
> python lote.py
A-01: 50.00 EUR
A-02: 70.00 EUR
```

Pruebas de caracterización en `test_presupuesto.py` (`unittest`), con `python -m unittest -v`:

```
test_plazo_ausente (test_presupuesto.TestPresupuesto.test_plazo_ausente) ... ok
test_plazo_normal (test_presupuesto.TestPresupuesto.test_plazo_normal) ... ok
Ran 2 tests
OK
```

Las pruebas fijan la conducta **actual**, no la deseada.

## Decisión pendiente

¿Un pedido sin plazo debe cobrarse como urgente?

- **Si es intencionado:** documentarlo en la ayuda de `--plazo` y mantener la prueba `test_plazo_ausente`.
- **Si es un error:** cambiar `presupuesto.py:2` (por ejemplo, usar `"normal"` por defecto o exigir el plazo) y actualizar esa prueba en el mismo cambio.

La decisión corresponde al responsable del negocio, no al análisis técnico. Hasta que se tome, el programa no se modifica.

## Preguntas de incorporación

Cinco preguntas para quien se incorpore al proyecto. Cada una se responde con citas al código o se marca como **duda pendiente**.

### 1. ¿Cómo ejecuto el programa y qué necesito?

Python 3.10 o superior y solo la biblioteca estándar (`README.md:9-11`). La entrada es `app.py`: `copias` es obligatorio (`app.py:6`) y `--plazo` es opcional (`app.py:7`). Ejemplo: `python app.py 100 --plazo normal`. Para el lote fijo: `python lote.py`.

### 2. ¿Dónde se calcula el precio y en qué unidad?

En `presupuesto.calcular` (`presupuesto.py:1-6`), que devuelve **céntimos**: 50 por copia (`presupuesto.py:3`) más 2000 de recargo urgente (`presupuesto.py:5`). La conversión a euros solo se hace al imprimir (`app.py:10`, `lote.py:6`).

**Duda pendiente:** de dónde salen las tarifas de 50 céntimos por copia y 20 EUR de recargo, y si siguen vigentes. Están fijas en el código y no hay ninguna referencia a su origen.

### 3. ¿Qué pasa si el pedido no indica plazo?

Llega `None` (`app.py:7`, sin `default`; `lote.py:3`, pedido `A-02`) y `presupuesto.py:2` lo convierte en `"urgente"`. Se cobran 7000 céntimos por 100 copias en lugar de 5000. Lo fija la prueba `test_plazo_ausente` (`test_presupuesto.py:10-11`).

**Duda pendiente:** si esta conducta es la política deseada. Ver «Decisión pendiente».

### 4. ¿Quién usa `calcular` y qué se rompe si la cambio?

La llaman `app.py:9` y `lote.py:5`, así que un cambio afecta a las dos entradas. Antes y después de tocarla hay que ejecutar `python -m unittest -v`, que cubre el plazo normal (`test_plazo_normal`, `test_presupuesto.py:7-8`) y el plazo ausente (`test_plazo_ausente`, `test_presupuesto.py:10-11`). Las pruebas no cubren el plazo `"urgente"` explícito ni las copias.

### 5. ¿Se validan los datos de entrada?

Solo en la línea de comandos y solo el tipo:

- `copias` debe ser entero (`app.py:6`): `python app.py 2.5` da error. Pero se aceptan `0` (0.00 EUR) y negativos (`python app.py -10 --plazo urgente` da 15.00 EUR).
- `--plazo` solo admite `normal` o `urgente` (`app.py:7`).
- `calcular` no valida nada: desde `lote.py`, `"Urgente"` o `"express"` se cobran como normal (`presupuesto.py:4`).

**Duda pendiente:** si hay que rechazar las copias a cero o negativas, y si `calcular` debe rechazar plazos desconocidos en lugar de cobrarlos como normales.
