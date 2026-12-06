# Lista de revisión de Python

Caso: `base/pedidos.py` frente a `propuesta/pedidos.py`. El diff solo cambia `MINIMO = 10` por `MINIMO = 5`.
Regla del almacén: descuento del 10 % desde diez unidades inclusive.

## Primera revisión

| Riesgo | Evidencia rastreable | Resultado | Decisión |
| --- | --- | --- | --- |
| Umbral: verificar un caso justo por debajo y otro justo en el límite. | `python base/pedidos.py 9 10.00` y `python propuesta/pedidos.py 9 10.00`; lo mismo con `10 10.00` y con `8 10.00` (`python reto.py contrastar`). | Con 9 unidades: base 90.00, propuesta 81.00. Con 10: las dos dan 90.00. Con 8: base 80.00, propuesta 72.00. | Fallo confirmado en la propuesta: descuenta de 5 a 9 unidades en contra de la regla. Rechazar el cambio y mantener `MINIMO = 10`. |
| Decimales: conservar la unidad y probar el punto medio de redondeo. | `python base/pedidos.py 1 0.125` (y lo mismo en la propuesta). | 0.12 en las dos: el punto medio se redondea hacia la cifra par. | Sin decisión: ninguna regla dice si debe dar 0.12 o 0.13. |
| Mutación: comprobar que la entrada no se altera si el contrato la preserva. | Llamada a `total(8, "10.00")` y lectura de las variables después. | Las entradas siguen igual. Son `int` y `str`, tipos que no se pueden modificar. | Sin decisión: no hay contrato escrito y el riesgo no se da con estos tipos. |
| Dependencias: comprobar identidad, versión y necesidad de cada paquete. | Imports de los dos archivos y diff entre ellos. | Las dos versiones solo importan `argparse`, `decimal` y `json`, que vienen con Python. El diff no añade ningún import. | Sin riesgo: no hay ningún paquete nuevo que aprobar. |
| Excepciones: ejecutar la entrada inválida y observar error y estado final. | `python base/pedidos.py 1 abc` y `python base/pedidos.py -1 10.00` (y lo mismo en la propuesta). | `1 abc`: traza de `decimal.InvalidOperation` con código de salida 1. `-1 10.00`: mensaje de uso "cantidad negativa" con código de salida 2. Igual en las dos versiones. | Fallo previo, no lo introduce el diff: abrir una incidencia aparte para capturar el precio inválido. |

## Segunda revisión: observaciones verificables

Para que una observación cuente como verificable debe cumplir tres condiciones: que se pueda repetir con un comando, que el resultado se pueda observar y que haya una regla o hecho que permita juzgar si es correcto.

| Observación | ¿Se repite con un comando? | ¿Resultado observable? | ¿Regla para juzgarlo? | Veredicto |
| --- | --- | --- | --- | --- |
| Umbral | Sí | Sí | Sí: desde diez inclusive | Verificable, se conserva |
| Dependencias | Sí | Sí | Sí: diff e imports | Verificable, se conserva |
| Excepciones | Sí | Sí | Sí: el propio código ya convierte los `ValueError` en error de uso | Verificable, se conserva |
| Decimales | Sí | Sí | No: no hay regla de redondeo | Ambigua, se descarta |
| Mutación | Sí | Sí | No: "si el contrato la preserva", y no hay contrato | Ambigua, se descarta |

Medida: 3 de 5 observaciones son verificables (60 %). Las 2 ambiguas se descartan de la lista. Pasarán a ser controles cuando haya una regla de redondeo o un contrato de entrada.

## Lista final

- Umbral: probar 9 y 10 unidades frente a la regla de negocio; con 9 no debe haber descuento y con 10 sí.
- Dependencias: comparar los imports de las dos versiones y justificar cada paquete nuevo.
- Excepciones: ejecutar una entrada inválida de cada tipo; debe salir un mensaje de uso, no una traza.
