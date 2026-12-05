# IA05 1.3 · Una tarea de tu sector por una rama

Demostración local de cómo delegar una tarea pequeña en una rama: normalizar identificadores (quitar espacios y pasar a mayúsculas). Se trabaja con una fuente versionada, un único archivo autorizado y una prueba que falla antes de la corrección y pasa después. No se sube ninguna rama ni se abre una pull request remota.

## Qué hay que hacer

```
python sector.py base        # muestra el encargo: fuente, archivo permitido y pendientes
python sector.py rama        # crea una rama en un repositorio temporal y muestra el diff de la propuesta
python sector.py comprobar   # ejecuta los casos antes y después de la corrección
```

Después hay que rellenar la tabla de [Ficha.md](Ficha.md) con una práctica propia.

Necesitas Python 3 y Git.

## Documentación

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Los pasos de la práctica y la tabla que hay que rellenar |
| [Encargo.md](Encargo.md) | La incidencia: la fuente (`entradas.csv` v1), el permiso (solo `normalizar.py`) y los pendientes, como la política de duplicados |

## Código y datos

- [sector.py](sector.py): el guion de la demostración (`base`, `rama` y `comprobar`).
- [normalizar.py](normalizar.py): la versión actual de la función. [normalizar-base.txt](normalizar-base.txt) y [normalizar-propuesta.txt](normalizar-propuesta.txt): las versiones de antes y después que usa la demostración.
- [validar_rama.py](validar_rama.py): compara cada caso de [entradas.csv](entradas.csv) con la salida esperada.
- [agente.py](agente.py): una consulta a Claude Code que `sector.py` no utiliza. Lee un `Solicitud.txt` que no está en esta carpeta, así que no funciona tal como está.
