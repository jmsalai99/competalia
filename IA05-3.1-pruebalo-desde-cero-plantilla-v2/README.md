# IA05 3.1 · Valida una respuesta y proyecta el coste

Práctica para impedir que una categoría desconocida llegue al sistema de soporte y estimar el gasto antes de conectar una API de producción. Un modelo clasifica diez mensajes ficticios, `practica.py` valida su respuesta y calcula cuánto costarían mil llamadas iguales. Las instrucciones originales están en [EMPIEZA-AQUI.md](EMPIEZA-AQUI.md).

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3. No hay que instalar nada más ni tener cuenta de API. Si tu Windows no reconoce `python`, usa `py`.

```
python practica.py validar resultados/ejemplo-invalido.json
python practica.py validar resultados/claude.json resultados/gpt.json resultados/gemini.json
python practica.py coste USO-EJEMPLO.json
```

| Comando | Resultado esperado | Código de salida |
| --- | --- | --- |
| `validar` con el ejemplo inválido | `RECHAZADO`: categoría inválida en el caso 1, `'urgente'` | 1 |
| `validar` con las tres respuestas | `JSON válido` y 10/10 en cada una | 0 |
| `coste` | 0.002000 USD por llamada y 2.00 USD por mil llamadas | 0 |

El código de salida 1 del primer comando es el comportamiento correcto, no un fallo de la práctica.

Para probar otra respuesta, pega [PETICION.txt](PETICION.txt) en un chat nuevo, guarda solo el array JSON en `resultados/` con un nombre distinto y pásalo por `validar`.

## Qué comprueba

- **`validar`** exige diez objetos con solo `id` y `categoria`, identificadores sin repetir y una de estas categorías: `envio`, `factura`, `devolucion` o `revisar`. Después cuenta cuántas coinciden con [REFERENCIA.json](REFERENCIA.json).
- **`coste`** aplica (tokens de entrada × tarifa de entrada + tokens de salida × tarifa de salida) / 1.000.000 y lo multiplica por mil.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [EMPIEZA-AQUI.md](EMPIEZA-AQUI.md) | Instrucciones originales, en seis pasos. |
| [practica.py](practica.py) | Los comandos `validar` y `coste`. |
| [PETICION.txt](PETICION.txt) | La petición que se envía al modelo, con los diez mensajes. |
| [REFERENCIA.json](REFERENCIA.json) | La clasificación con la que se compara cada respuesta. |
| [USO-EJEMPLO.json](USO-EJEMPLO.json) | Tokens y tarifas de ejemplo: 500 de entrada, 100 de salida, 2 y 10 USD por millón. |
| [resultados/ejemplo-invalido.json](resultados/ejemplo-invalido.json) | Ejemplo didáctico que debe rechazarse. |
| [claude.json](resultados/claude.json), [gpt.json](resultados/gpt.json), [gemini.json](resultados/gemini.json) | Respuestas incluidas en la plantilla. |
| [resultados/claude-opus-5-5.json](resultados/claude-opus-5-5.json) | Respuesta añadida al hacer el paso 3, con Claude Opus 5.5 en Claude Code: 10/10. |

## Límites

- **Válido no significa acertado.** Una categoría permitida pero mal asignada da `JSON válido`, 9/10 y código 0. El código de salida solo avisa de respuestas rechazadas.
- **Solo se acepta el array.** Si el chat lo envuelve en marcas de bloque de código, el archivo se rechaza.
- **Los 2 USD son un supuesto.** Ni los tokens ni las tarifas de `USO-EJEMPLO.json` proceden de una llamada real.
- **El coste solo contempla entrada y salida.** La caché y las herramientas con tarifa propia se calculan aparte.
- **La respuesta de Claude Opus 5.5 no es una prueba en limpio.** Se generó en una conversación que ya conocía el enunciado y el código del validador, aunque no `REFERENCIA.json`.

## Pendiente

- **Paso 3:** repetir la petición en un chat nuevo, sin contexto previo.
- **Paso 5:** medir una llamada en un proyecto de API autorizado y anotar sus tokens y las tarifas vigentes en una copia de `USO-EJEMPLO.json`. No se ha hecho ninguna llamada de API. Las claves no se guardan en el repositorio.
- **Paso 6:** confirmar con quien controla el presupuesto qué límite o alertas tiene el proyecto y si al alcanzarlos se corta el servicio o solo se envía un aviso.

Sin cuenta de API basta con los pasos 1 a 4.
