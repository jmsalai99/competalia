# Mapa del proyecto: plazo y recargo

Análisis de lectura del programa de presupuestos de la imprenta. No se ha modificado ningún archivo del programa.

## Flujo

1. **Entrada.** `app.py:5-8` lee `copias` (entero, obligatorio) y `--plazo` (opcional, `normal` o `urgente`). Sin `--plazo`, el valor es `None`. `lote.py:3` usa un diccionario fijo de pedidos: `A-01` con `(100, "normal")` y `A-02` con `(100, None)`.
2. **Llamada.** `app.py:9` y `lote.py:5` llaman a `presupuesto.calcular(copias, plazo)`. Las dos llamadas están en código de módulo, no dentro de una función.
3. **Plazo por defecto.** `presupuesto.py:2` cambia un plazo vacío (`None` o cadena vacía) por `"urgente"`.
4. **Base.** `presupuesto.py:3` calcula `copias * 50` céntimos.
5. **Recargo.** `presupuesto.py:5` suma 2000 céntimos (20 EUR) si el plazo es `"urgente"`.
6. **Salida.** `app.py:10` y `lote.py:6` imprimen `total / 100` en EUR.

Dependencias: solo `argparse` (librería estándar) y `presupuesto.calcular`.

## Referencias revisadas

| Archivo:línea | Qué contiene |
|---|---|
| `app.py:3` | `from presupuesto import calcular` |
| `app.py:7` | Opción `--plazo`, opcional, `choices=("normal", "urgente")` |
| `app.py:9` | Llamada a `calcular(args.copias, args.plazo)` |
| `presupuesto.py:2` | `plazo = plazo or "urgente"` |
| `presupuesto.py:5` | `return base + 2000` (recargo) |
| `lote.py:1` | `from presupuesto import calcular` |
| `lote.py:5` | Llamada a `calcular(copias, plazo)` dentro del bucle |

Solo se leyeron estos tres archivos del programa.

## Riesgo

- **Principal: plazo ausente = urgente.** Si falta el plazo, se cobra el recargo de 20 EUR sin avisar. Afecta a la línea de comandos (`python app.py 100`) y al pedido `A-02` del lote.
- **Secundario: no se validan las copias.** Se aceptan cero y números negativos. Según el código, `calcular(-10, "urgente")` daría 1500 céntimos; no se ha ejecutado.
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
test_plazo_ausente_cobra_recargo_urgente ... ok
test_plazo_normal_sin_recargo ... ok
Ran 2 tests
OK
```

Las pruebas fijan la conducta **actual**, no la deseada.

## Decisión pendiente

¿Un pedido sin plazo debe cobrarse como urgente?

- **Si es intencionado:** documentarlo en la ayuda de `--plazo` y mantener la prueba `test_plazo_ausente_cobra_recargo_urgente`.
- **Si es un error:** cambiar `presupuesto.py:2` (por ejemplo, usar `"normal"` por defecto o exigir el plazo) y actualizar esa prueba en el mismo cambio.

La decisión corresponde al responsable del negocio, no al análisis técnico. Hasta que se tome, el programa no se modifica.
