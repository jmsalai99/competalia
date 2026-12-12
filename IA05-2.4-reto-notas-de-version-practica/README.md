# IA05 2.4 · Reto: convertir 20 commits en notas de versión

Práctica que parte de veinte commits ficticios y los reduce a dos notas públicas para usuarios, cada una vinculada a un commit real. El resto se separa en cambios internos y en candidatos que el título por sí solo no permite publicar. Las instrucciones originales y la tabla rellenada están en [Ficha.md](Ficha.md).

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3 y Git, y ejecuta, en orden:

```
python reto.py base
python reto.py revisar
python reto.py contrastar
```

| Paso | Qué hace |
| --- | --- |
| `base` | Crea el repositorio local `historial-local/` con un commit por cada línea de `Cambios-ficticios.txt` y escribe `Historial.txt`. No hay repositorio remoto. Si la carpeta ya existe, solo vuelve a escribir `Historial.txt`. |
| `revisar` | Opcional: necesita acceso autorizado a Claude Code. Envía `Solicitud.txt` a `claude -p` con solo las herramientas de lectura (`Read`, `Glob`, `Grep`) y muestra la respuesta por pantalla. No la guarda en ningún archivo. |
| `contrastar` | Busca en el historial los dos mensajes que respaldan las notas, se detiene si no encuentra exactamente dos y muestra `Notas-revisadas.md`. No comprueba el texto de las notas. |

`historial-local/` es un repositorio Git anidado y está en el `.gitignore` de la raíz: no se versiona.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [reto.py](reto.py) | Ejecuta los tres pasos. |
| [agente.py](agente.py) | Lanza la consulta de solo lectura a Claude Code que usa `revisar`. |
| [Cambios-ficticios.txt](Cambios-ficticios.txt) | Los veinte mensajes de commit, del más antiguo al más reciente. |
| [Solicitud.txt](Solicitud.txt) | La petición que se envía al agente. |
| [Historial.txt](Historial.txt) | Salida de `git log -20 --oneline`: SHA corto y mensaje, del más reciente al más antiguo. |
| [Notas-revisadas.md](Notas-revisadas.md) | Las dos notas públicas, cada una con su SHA. |
| [Ficha.md](Ficha.md) | Instrucciones y tabla con la decisión de publicar o excluir cada cambio. |

## Resultado

| Nota para usuarios | Commit que la respalda |
| --- | --- |
| Las referencias vacías ahora se rechazan con un mensaje visible. | `d535c1e` Rechaza referencias vacías con un mensaje visible |
| Se corrigió el comando de almacén en el README. | `1882186` Corrige el comando de almacén en el README |

De los otros dieciocho commits, uno (`5453d14`) documenta el mensaje de rechazo y apoya la primera nota, once son internos (helper, limpieza, pruebas y documentación del equipo) y seis quedan excluidos hasta abrir el commit real, porque el título sugiere un efecto que el diff no sustenta. El detalle está en la tabla de [Ficha.md](Ficha.md).

Una segunda lectura independiente, de solo lectura, dio las notas por publicables con tres cambios que ya están aplicados: decir que la referencia se rechaza y no solo que aparece un mensaje, escribir «README» en lugar de «guía», y quitar del texto público la frase sobre el helper interno.

## Límites

- **Los SHA cambian en cada generación.** Dependen de la fecha del commit. Si se borra `historial-local/` y se repite `base`, `Historial.txt` tendrá otros SHA y los de `Notas-revisadas.md`, `Ficha.md` y este README dejarán de coincidir. Los mensajes no cambian.
- **El diff no aporta evidencia.** Cada commit solo reescribe una línea de `registro.txt` con su propio mensaje. Por eso las notas no afirman el texto del mensaje de rechazo ni cuál era el error del comando.
- **El rango no se identifica por versiones.** El repositorio local no tiene etiquetas, así que el rango es «los últimos veinte commits». En un proyecto real conviene un rango entre dos etiquetas, por ejemplo `git log v1.3.0..v1.4.0 --oneline`.

## Pendiente

- **Candidatos sin resolver:** `99d44e0` (prefijo de almacén), `62c7c3e` (prefijo WEB), `2c992cf` (espaciado de la ventana), `69a935d`, `0654f96` y `3b30499` podrían afectar al usuario. Decidirlo exige el código real, que esta práctica no incluye.
- **Origen del ZIP:** la ficha pide extraerlo, pero no dice de dónde se obtiene.
