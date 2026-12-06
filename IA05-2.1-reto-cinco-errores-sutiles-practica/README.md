# IA05 2.1 · Reto: cinco errores sutiles

Se afina una lista de revisión de Python con una calculadora de pedidos ficticia. La propuesta de cambio solo toca una línea: baja el umbral de descuento de `MINIMO = 10` a `MINIMO = 5`. La regla del almacén concede el descuento desde diez unidades, ambas incluidas. El script no modifica archivos ni instala paquetes.

## Qué hay que hacer

1. Ver la lista corta de partida ([Lista-borrador.md](Lista-borrador.md)) y localizar qué le falta. Solo dice "lee el diff" y "ejecuta las pruebas", sin riesgos concretos ni resultado esperado:
   ```
   python reto.py base
   ```
2. Leer [Solicitud.txt](Solicitud.txt) y, con acceso autorizado a Claude Code (opcional), pedir cinco fallos sutiles con una comprobación por fallo. El agente solo puede leer archivos:
   ```
   python reto.py revisar
   ```
3. Comparar la base con la propuesta en el caso de 8 unidades a 10 EUR:
   ```
   python reto.py contrastar
   # base: 80.00 EUR (correcto, 8 < 10)
   # propuesta: 72.00 EUR (descuento indebido)
   ```
4. Adaptar [Lista-revisada.md](Lista-revisada.md) a la plantilla de [Ficha.md](Ficha.md). Después, en una segunda revisión, medir qué observaciones son verificables y descartar las ambiguas.

## Resultado

Una observación cuenta como verificable si se puede repetir con un comando, da un resultado que se puede ver y hay una regla con la que juzgarlo.

| Riesgo | Veredicto | Decisión |
| --- | --- | --- |
| Umbral de descuento | Verificable: con 9 unidades la base da 90.00 y la propuesta 81.00; con 10, las dos dan 90.00 | Fallo confirmado. Rechazar la propuesta y mantener `MINIMO = 10` |
| Excepciones | Verificable: un precio no numérico (`1 abc`) termina con una traza de `decimal.InvalidOperation` en lugar de un mensaje de uso | Fallo que ya estaba en la base y no introduce el diff: incidencia aparte |
| Dependencias | Verificable: las dos versiones solo importan `argparse`, `decimal` y `json` | Sin riesgo |
| Decimales y redondeo | Ambigua: `1 0.125` da 0.12 y no hay regla de redondeo | Se descarta |
| Mutación de la entrada | Ambigua: no hay contrato que obligue a preservar la entrada | Se descarta |

Resultado: 3 de 5 observaciones son verificables. El detalle, con los comandos y las salidas, está en [Ficha.md](Ficha.md) y en [Lista-revisada.md](Lista-revisada.md).

## Documentación

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Los pasos del reto y la tabla de resultados con las cinco filas |
| [Lista-borrador.md](Lista-borrador.md) | La lista corta de partida |
| [Lista-revisada.md](Lista-revisada.md) | La lista adaptada a la plantilla, la segunda revisión y la lista final |
| [Solicitud.txt](Solicitud.txt) | La solicitud al agente (máximo 75 palabras) |

## Código

- [reto.py](reto.py): la entrada por línea de comandos (`base`, `revisar`, `contrastar`).
- [agente.py](agente.py): lanza Claude Code en modo no interactivo con solo `Read`, `Glob` y `Grep`.
- [base/pedidos.py](base/pedidos.py): la calculadora actual (`MINIMO = 10`).
- [propuesta/pedidos.py](propuesta/pedidos.py): la propuesta de cambio (`MINIMO = 5`).
