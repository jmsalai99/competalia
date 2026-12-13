# IA05 3.1 · Clasificar con un servicio HTTP local

Práctica para poner un clasificador de mensajes detrás de una API local y medirlo con veinte casos ficticios. El servicio valida la entrada, pide a Claude Code una categoría (`pedido`, `factura`, `incidencia` o `revisión`) y deriva los casos dudosos a `revisión`. Las instrucciones originales y la tabla de resultados están en [Ficha.md](Ficha.md).

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3.11 o posterior. No hay que instalar dependencias de Python. `consulta` y `medir` necesitan Claude Code con una sesión autorizada; `informe` funciona sin cuenta.

```
python cierre.py informe
python cierre.py consulta
python cierre.py medir
```

| Comando | Qué hace | Consume cuota |
| --- | --- | --- |
| `informe` | Resume las mediciones guardadas en `mediciones.json` | No |
| `consulta` | Envía un POST válido (200, categoría `pedido`) y otro con el texto vacío (400, sin llamar al proveedor) | Sí, una llamada |
| `medir` | Envía los veinte casos de `clasificador.csv` y muestra el informe | Sí, veinte llamadas |

**`medir` sobrescribe `mediciones.json`** si las veinte respuestas son correctas (HTTP 200). Si alguna falla, conserva el archivo anterior.

El servidor escucha solo en `127.0.0.1`, en un puerto libre, y se cierra al terminar cada comando. El modelo por defecto es `sonnet`; se cambia con la variable de entorno `IA05_MODELO`.

## Resultado medido

Lote del 13 de diciembre de 2026, guardado en [mediciones.json](mediciones.json):

| Medida | Total de los veinte casos |
| --- | --- |
| Modelo devuelto | `claude-sonnet-5-5` |
| Aciertos | 20/20 |
| Tokens nuevos | 40 de entrada y 1260 de salida |
| Tokens de caché | 53 261 de lectura y 26 575 de escritura |
| Coste facturado | No disponible con esta conexión |

Al repetir `medir`, los tokens pueden variar.

## Cómo responde el servicio

| Situación | HTTP |
| --- | --- |
| Texto de 1 a 320 caracteres y clasificación válida | 200 |
| Texto vacío o demasiado largo, JSON no válido o ruta distinta de `/clasificar` | 400 |
| Claude Code no está disponible o no devuelve una categoría válida | 503 |

Después de clasificar, una regla de palabras clave contrasta la propuesta del modelo. Si el mensaje no contiene palabras de esa categoría, o las contiene de varias, la respuesta es `revisión`.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Instrucciones originales, en cuatro pasos, y la tabla de resultados rellenada. |
| [cierre.py](cierre.py) | El servidor local y los comandos `consulta`, `medir` e `informe`. |
| [lab.py](lab.py) | La llamada a Claude Code y la regla de palabras clave. |
| [clasificador.csv](clasificador.csv) | Los veinte mensajes ficticios con su categoría esperada. |
| [mediciones.json](mediciones.json) | El resultado de cada caso en el último lote completo. |

## Límites

- **El 20/20 mide el servicio completo, no solo el modelo.** `mediciones.json` guarda la categoría final, después de la regla de palabras clave, y no la propuesta original.
- **La regla es prudente.** «¿Cuándo recibiré el paquete?» acaba en `revisión` aunque el modelo proponga `pedido`, porque no contiene ninguna de las palabras previstas.
- **Veinte casos son pocos.** Sirven para la práctica, no para decidir si el servicio está listo para producción.
- **Los tokens no equivalen a un precio.** Los de caché se anotan aparte porque no se tarifan igual que los nuevos.

## Pendiente

- **Revisión humana:** cuatro casos quedan en `revisión` (C04, C12, C13 y C20). Es la categoría esperada en los cuatro.
- **Paso 4:** consultar el coste en el panel de la cuenta, si se necesita.
