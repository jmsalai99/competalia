# IA05 3.2 · Responde con documentos y comprueba la cita

Práctica para que un modelo responda a preguntas de soporte solo con los pasajes recuperados de unos manuales ficticios, cite cada uno y responda «No consta» si no hay una fuente autorizada. Las instrucciones originales están en [EMPIEZA-AQUI.md](EMPIEZA-AQUI.md).

## Procedencia de las respuestas

**Solo la respuesta de Claude de `mi-claude.json` es una prueba propia.** Las de GPT y Gemini son las grabadas que incluye el material: no se han repetido por no tener cuenta en esos servicios.

| Archivo | Modelo | Procedencia | Citas exactas | Abstenciones correctas |
| --- | --- | --- | --- | --- |
| [mi-claude.json](mi-claude.json) | Claude Fable 5.2 | **Prueba propia**, 13 de diciembre de 2026 | 5/5 | 5/5 |
| [32-gpt.json](32-gpt.json) | GPT-6.2 Sol | Grabada, incluida en el material | 5/5 | 5/5 |
| [32-gemini.json](32-gemini.json) | Gemini 4 Neon (Low) | Grabada, incluida en el material | 5/5 | 5/5 |

La prueba propia se hizo enviando todo [PETICION.txt](PETICION.txt) con Claude Code en una sesión nueva, sin herramientas y desde una carpeta vacía, sin acceso a las respuestas grabadas. El material incluye también una respuesta grabada de Claude Sonnet 5.5, [32-claude.json](32-claude.json), con el mismo resultado.

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3.11 o posterior. No hay que instalar nada más ni tener cuenta de API.

```
python practica.py inicial
python rag.py preparar
python rag.py verificar mi-claude.json 32-gpt.json 32-gemini.json
```

| Comando | Resultado esperado | Código de salida |
| --- | --- | --- |
| `practica.py inicial` | `FALLO C1`: confunde el BR-4 con el BR-40 y devuelve 30 días en lugar de 90 | 2 |
| `rag.py preparar` | Genera `PETICION.txt` y `contexto.json` con diez preguntas | 0 |
| `rag.py verificar` | 5/5 citas exactas y 5/5 abstenciones correctas en cada archivo | 0 |

El fallo del primer comando está preparado para reproducirlo: no es un error de la práctica.

## Paso 6: dos preguntas nuevas

La carpeta [paso-6](paso-6) es una copia de la práctica con doce preguntas en lugar de diez. Está separada porque las respuestas grabadas solo cubren las diez originales y no pasarían la verificación con el CSV ampliado.

| Caso | Pregunta | Evidencia | Respuesta de Claude |
| --- | --- | --- | --- |
| C6 | ¿Cada cuánto se limpia el filtro del BR-60? | [07-br-60-filtro.md](paso-6/07-br-60-filtro.md), §2: 45 días | 45 días, con la cita exacta |
| N6 | ¿Cada cuánto se limpia el filtro del BR-6? | Ninguna: ese modelo no tiene manual | «No consta» |

Los nombres BR-6 y BR-60 se parecen a propósito, como BR-4 y BR-40. Con el criterio inicial, la búsqueda devolvería para el BR-6 los 30 días del BR-40.

Cambios respecto a la práctica original: las dos filas de [consultas.csv](paso-6/consultas.csv) y «los doce identificadores» en la instrucción de [rag.py](paso-6/rag.py). La respuesta, [paso-6/mi-claude.json](paso-6/mi-claude.json), es una prueba propia con Claude Fable 5.2, hecha igual que la anterior. No se ha probado con GPT ni con Gemini.

Para comprobarlo, desde la carpeta `paso-6`:

```
python practica.py verificar
python practica.py ausencias
python rag.py verificar mi-claude.json
```

El resultado esperado es 6/6 en las citas y 6/6 en las abstenciones, con código de salida 0.

## Límites

- **El verificador no lee la redacción.** Comprueba la cita y la abstención, pero no si el texto de la respuesta dice lo mismo que el pasaje. Esa comparación se hizo aparte: las cifras de las respuestas de la tabla coinciden con sus pasajes.
- **`rag.py respuestas` solo admite los archivos grabados.** Necesita el nombre del modelo, y `mi-claude.json` contiene solo el array.
- **El permiso es simulado.** La columna `perfil` de `consultas.csv` decide qué fuentes se pueden leer, y cualquiera que edite el archivo puede cambiarla. Una aplicación de empresa debe tomar el permiso de la cuenta autenticada antes de entregar un pasaje al modelo.
