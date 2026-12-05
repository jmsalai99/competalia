# IA05 1.3 · Sección 6 · Trazabilidad y plantillas

Hay que normalizar un CSV ficticio de pedidos a unidades y decidir qué filas pueden pasar al informe y cuáles necesitan revisión. Cada resultado debe conservar la fila de origen, el valor original y la regla aplicada.

## Qué hay que hacer

1. Leer el diccionario de datos ([PLANTILLA.md](PLANTILLA.md)) y redactar el análisis con evidencia.
2. Ejecutar el normalizador y la prueba:
   ```
   python normalizar.py
   python -m unittest -v
   ```
   El primer comando genera `normalizados.csv` (aceptadas) y `revision.csv` (pendientes).
3. Pedir una segunda lectura independiente.
4. Cerrar con los recuentos, la decisión y cómo se llevaría el método al trabajo.

Necesitas Python 3. No hace falta instalar paquetes.

## Documentación

| Archivo | Contenido |
| --- | --- |
| [LEEME.md](LEEME.md) | La guía completa, el enlace a Moodle, los resultados esperados por fila y una variante |
| [PLANTILLA.md](PLANTILLA.md) | El diccionario de datos: campos, reglas y qué hacer si falta un dato |
| [01-analisis-con-evidencia.md](01-analisis-con-evidencia.md) | Plantilla 1: el análisis fila a fila, separando hechos, inferencias y pendientes |
| [02-revision-independiente.md](02-revision-independiente.md) | Plantilla 2: la segunda lectura, la prueba ejecutada y por qué solo se aceptan 2 de las 5 filas |
| [03-cierre-y-transferencia.md](03-cierre-y-transferencia.md) | Plantilla 3: los recuentos, la decisión, los pendientes con su responsable y la transferencia |

## Código y datos

- [normalizar.py](normalizar.py): el normalizador (`unidades` × 1, `cajas` × 12).
- [test_trazabilidad.py](test_trazabilidad.py): una prueba congelada sobre el lote original.
- [lote.csv](lote.csv): la entrada. [normalizados.csv](normalizados.csv) y [revision.csv](revision.csv): las salidas.
