# IA05 1.3 · Ramas y pull requests

Práctica local con datos ficticios. Una calculadora de pedidos (Tkinter) admite descuentos de más del 100 % y devuelve totales negativos (incidencia INC-013). Se corrige en una rama propia, con un agente de permisos limitados, y el cambio pasa por revisión antes de fusionarlo en `main`.

## Qué hay que hacer

1. Crear la línea base con Git y reproducir el fallo: con 100 € y un descuento del 101 %, sale −1,00 €.
2. Abrir una rama por tarea: `fix/013-descuento` para la calculadora y `docs/014-guia` para la guía de uso. A cada agente se le da permiso para un solo archivo.
3. Preparar la revisión. Hay que validar con `python validar.py todos` y rellenar la descripción de la pull request.
4. Fusionar en `main` y volver a probar los casos 101 %, 100 % y 15 %.

Necesitas Git y Python 3 con Tkinter. Para repetir la parte del agente, también necesitas acceso autorizado a Claude Code.

## Documentación

| Archivo | Contenido |
| --- | --- |
| [LEEME.md](LEEME.md) | La guía completa paso a paso, con los comandos |
| [INC-013.md](INC-013.md) | La incidencia y los tres casos esperados |
| [PLANTILLA-PR.md](PLANTILLA-PR.md) | La descripción de la pull request: qué cambia, por qué, validación, riesgos y uso de IA |
| [AYUDA.md](AYUDA.md) | Cómo abrir la calculadora (tarea 014) |
| [ENCARGO-A.txt](ENCARGO-A.txt) · [ENCARGO-B.txt](ENCARGO-B.txt) | Los encargos de los agentes A (calculadora) y B (guía) |
| [permiso-a.json](permiso-a.json) · [permiso-b.json](permiso-b.json) | Los permisos de cada agente |
| [REVISION.md](REVISION.md) | Un marcador ficticio que sirve para comprobar que se deniega una edición |

## Código

- [calculadora_pedidos.py](calculadora_pedidos.py): la calculadora. Las reglas P-01 (descuento del 0 al 100 %) y P-02 (redondeo al céntimo) están en el docstring.
- [validar.py](validar.py): las comprobaciones `exceso`, `normal`, `tope` y `todos`.
