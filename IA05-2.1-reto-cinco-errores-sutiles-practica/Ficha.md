# IA05 2.1 · Afina la lista de revisión de Python

Extrae el ZIP, abre una terminal aquí y usa Python 3. Con acceso autorizado a Claude Code, ejecuta python reto.py revisar. La consulta solo lee archivos.
1. Ejecuta python reto.py base. Localiza qué falta en la lista corta.
2. Lee Solicitud.txt. Pide cinco fallos sutiles y una comprobación por fallo.
3. Ejecuta python reto.py contrastar. Ocho unidades a diez euros dan 80 EUR según la base y 72 EUR según la propuesta. La regla del almacén concede descuento desde diez inclusive.
4. Adapta Lista-revisada.md a tu plantilla. En una segunda revisión, mide qué observaciones eran verificables y descarta las ambiguas.

| Riesgo | Evidencia rastreable | Resultado | Decisión |
| --- | --- | --- | --- |
| Umbral de descuento | `python reto.py contrastar` (8 × 10.00); `python base/pedidos.py 9 10.00` y `10 10.00`, y lo mismo en la propuesta | 8 unidades: base 80.00, propuesta 72.00. 9 unidades: base 90.00, propuesta 81.00. 10 unidades: 90.00 en las dos | Fallo confirmado: la propuesta descuenta desde 5 unidades y la regla dice desde diez inclusive. Rechazar el cambio y mantener `MINIMO = 10` |
| Excepciones | `python base/pedidos.py 1 abc` y `-1 10.00`, y lo mismo en la propuesta | `1 abc`: traza de `decimal.InvalidOperation` y código de salida 1. `-1 10.00`: mensaje de uso con código de salida 2. Igual en las dos versiones | Verificable. Fallo que ya estaba en la base, fuera del diff: abrir una incidencia aparte |
| Dependencias | Diff entre las dos versiones e imports de `base/pedidos.py` y `propuesta/pedidos.py` | Solo `argparse`, `decimal` y `json`, que vienen con Python. El diff solo cambia `MINIMO` | Verificable. Sin riesgo: no hay ningún paquete nuevo |
| Decimales y redondeo | `python base/pedidos.py 1 0.125`, y lo mismo en la propuesta | 0.12 en las dos: el punto medio se redondea hacia la cifra par | Ambigua: no hay regla de redondeo. Se descarta |
| Mutación de la entrada | Llamada a `total(8, "10.00")` y lectura de las entradas después | Las entradas siguen igual. Son `int` y `str`, tipos que no se pueden modificar | Ambigua: no hay contrato que obligue a preservarlas. Se descarta |

Duplica la fila cinco veces. Los datos y las dependencias del caso son ficticios.
