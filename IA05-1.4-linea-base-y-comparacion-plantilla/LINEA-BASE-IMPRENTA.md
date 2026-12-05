# Línea base · Presupuestos de imprenta

Fuentes: «original/Ficha.md», `original/base` y `original/candidata`. Comandos ejecutados desde «original» con `python -B` para no generar caché.

## 1. Resultado que se conserva (línea base = `base`)

| Entrada | Comando | `base` | `candidata` | ¿Cambia? |
|---|---|---:|---:|---|
| 100 copias, plazo normal | `python base/app.py 100 --plazo normal` | 50.00 EUR | 50.00 EUR | No |
| 100 copias, plazo urgente | `python base/app.py 100 --plazo urgente` | 70.00 EUR | 70.00 EUR | No |
| 100 copias, **sin plazo** | `python base/app.py 100` | **70.00 EUR** | **50.00 EUR** | **Sí, −20 EUR** |
| Lote A-01 (100, normal) | `python lote.py` (dentro de cada carpeta) | 50.00 EUR | 50.00 EUR | No |
| Lote A-02 (100, sin plazo) | `python lote.py` (dentro de cada carpeta) | **70.00 EUR** | **50.00 EUR** | **Sí, −20 EUR** |

Prueba de regresión (`python comprobar.py base` / `python comprobar.py candidata`):

- `base`: 2 de 2 correctas.
- `candidata`: 1 de 2. `test_plazo_vacio` falla porque espera «Presupuesto: 70.00 EUR» y obtiene «Presupuesto: 50.00 EUR».

## 2. El cambio

Las dos carpetas solo difieren en una línea de `presupuesto.py`:

```diff
-    plazo = plazo or "urgente"
+    plazo = plazo or "normal"
```

Si no se indica plazo, `base` aplica el recargo urgente (+20 EUR) y `candidata` no lo aplica. El precio por copia y el recargo urgente no cambian. El cambio afecta a todo pedido que llegue sin plazo, tanto por línea de comandos como por lote. La opción `--plazo` solo admite `normal` o `urgente`, así que «sin plazo» significa no pasar la opción.

## 3. Consulta para negocio

> En los presupuestos de imprenta, cuando el pedido no indica plazo, el sistema actual lo cobra como **urgente**: 100 copias cuestan 70 EUR. Hay una propuesta para cobrarlo como **normal**, que serían 50 EUR. ¿Qué plazo debe aplicarse por defecto a un pedido sin plazo? Si cambia a normal, ¿desde qué fecha se aplica y qué hacemos con los presupuestos ya emitidos sin plazo?

Respuesta de negocio (2026-12-05): **sin plazo = urgente**. Se mantiene la regla de `base` (100 copias = 70 EUR).

**Aplicado (opción A):** en `candidata/presupuesto.py:2`, `plazo or "normal"` vuelve a ser `plazo or "urgente"`. Resultado: `comprobar.py base` y `comprobar.py candidata` dan 2/2 OK, `diff -r base candidata` no muestra diferencias y el lote A-02 vuelve a 70,00 EUR. El «cambio ensayado» queda descartado. `comprobar.py` no se ha tocado.

**Prueba añadida (2026-12-05):** `test_plazo_urgente` en `comprobar.py` espera 70,00 EUR con `--plazo urgente`. `base` y `candidata` dan 3/3 OK. En una copia con el recargo roto, la prueba falla, así que detecta el error.

Siguen abiertas las preguntas sobre el texto vacío, el recargo fijo y las 0 copias.

## 4. Decisión

- **Decisión:** **detener** `candidata`. Se conserva `base` como línea base, en línea con «original/Ficha.md».
  **Resuelto el 2026-12-05:** negocio confirma «urgente» y se aplica la opción A (ver apartado 3).
- **Evidencia:** `comprobar.py candidata` falla en `test_plazo_vacio` (50 EUR frente a 70 EUR) y el lote A-02 baja de 70 a 50 EUR. El diff muestra una sola línea cambiada.
- **Qué desbloquea el cambio:**
  - Si negocio confirma «urgente» por defecto, se descarta `candidata`.
  - Si negocio confirma «normal», se actualiza el resultado esperado de `test_plazo_vacio` a 50 EUR, con referencia a esa confirmación, y se vuelven a ejecutar las dos pruebas.
- **Hueco en la prueba:** `comprobar.py` no cubre `--plazo urgente`. Lo he comprobado a mano (70 EUR en las dos versiones). Convendría añadir esa prueba antes de aprobar cualquier cambio.

## 5. Comparación de tiempos

Ver «COMPARACION-REVISION.md». Para la variante del importador, ver «contactos/FICHAS-CASO-CONTACTOS.md».
