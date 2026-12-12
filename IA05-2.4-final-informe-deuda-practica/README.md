# IA05 2.4 · Cierre de una refactorización: informe de deuda

Práctica que cierra el refactor de las etiquetas de pedido: se quita la limpieza de referencias duplicada, se comprueba que la documentación sigue siendo válida y se deja por escrito qué deuda queda. Las instrucciones originales están en [Ficha.md](Ficha.md).

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3 y ejecuta, en orden:

```
python cierre.py refactor
python cierre.py documentacion
python cierre.py deuda
```

| Paso | Qué hace |
| --- | --- |
| `refactor` | Muestra las 20 primeras líneas del diff entre `pedidos.py` y `pedidos-refactor.py`. No modifica archivos. |
| `documentacion` | En una carpeta temporal, pasa las tres pruebas al original y a la copia con el cambio, y comprueba en esta los dos comandos de etiquetas. Se detiene si algo no coincide. |
| `deuda` | Muestra `Informe-deuda.md`. |

## Archivos

| Archivo | Contenido |
| --- | --- |
| [pedidos.py](pedidos.py) | Programa original, con la limpieza duplicada. Se conserva así como base de comparación. |
| [pedidos-refactor.py](pedidos-refactor.py) | El mismo programa con la limpieza extraída a `normalizar_codigo`. |
| [test_pedidos.py](test_pedidos.py) | Las tres pruebas: canal web, canal almacén y código vacío. |
| [cierre.py](cierre.py) | Ejecuta los tres pasos. |
| [README-revisado.md](README-revisado.md) | Instrucciones de uso de `pedidos.py`. Es «el README» que menciona la ficha. |
| [Informe-deuda.md](Informe-deuda.md) | Informe de lo resuelto y lo pendiente. |
| [Ficha.md](Ficha.md) | Instrucciones, tabla de deuda rellenada y aclaraciones previstas. |

## Resultado

`publicar_web` y `publicar_almacen` conservan nombre, parámetros y prefijo. Solo cambia dónde se limpia y valida la referencia.

| Comprobación | Salida |
| --- | --- |
| `python pedidos.py web " ab-12 "` | `WEB-AB-12` |
| `python pedidos.py almacen " ab-12 "` | `ALM-AB-12` |
| `python pedidos.py web "  "` | `error: código vacío`, con código de salida 2 |
| `python -m unittest -q` | `Ran 3 tests` y `OK` |

Las cuatro se ejecutaron sobre `pedidos.py` desde una extracción limpia, con Python 3.15.2. En la copia con el cambio, `cierre.py documentacion` comprueba los dos comandos de etiquetas y las tres pruebas, que incluyen el rechazo de códigos vacíos.

## Pendiente

- **Aplicar el refactor:** la limpieza compartida que el informe da por resuelta solo está en `pedidos-refactor.py`; `pedidos.py` sigue duplicado.
- **Tercer canal:** su formato queda sin definir hasta recibir un ejemplo válido y uno inválido. Responsable propuesto: coordinación del almacén. Fecha por acordar.
- **Relevo:** falta que otra persona repita las instrucciones desde una extracción limpia y registrar las aclaraciones que necesite. Las de [Ficha.md](Ficha.md) son solo previsiones de un ensayo hecho con Claude.
- **Origen del ZIP:** la ficha pide extraerlo, pero no dice de dónde se obtiene.
