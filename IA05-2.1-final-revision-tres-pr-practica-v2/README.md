# IA05 2.1 · Revisión de tres propuestas con una lista de revisión

Se aplica una lista de revisión a tres propuestas de cambio ficticias (PR-01 a PR-03). Primero las revisa un agente de solo lectura y después una persona comprueba cada comentario antes de decidir. Luego se repite el método con tres cambios reales del repositorio. El script no abre ninguna PR remota ni instala paquetes.

## Qué hay que hacer

1. Ver la lista de revisión y llevarla a la plantilla de PR del repositorio ([.github/pull_request_template.md](../.github/pull_request_template.md)):
   ```
   python cierre.py plantilla
   ```
2. Leer [Cambios.txt](Cambios.txt) y [Solicitud.txt](Solicitud.txt) y, con acceso autorizado a Claude Code (opcional), pedir la revisión en solo lectura. La respuesta se guarda en [Respuesta-rodaje.txt](Respuesta-rodaje.txt):
   ```
   python cierre.py revisar
   ```
3. Comprobar los importes, la dependencia y el comando de ayuda, y anotar en [Ficha.md](Ficha.md) qué comentarios aportan evidencia y qué se decide:
   ```
   python cierre.py contrastar
   # PR-01: 8 unidades -> 72 EUR; esperado 80 EUR. PEDIR CAMBIOS.
   # PR-02: dependencia fuera de la lista permitida. PEDIR CAMBIOS.
   # PR-03: el comando de README funciona. ACEPTAR.
   ```
4. Adaptar la solicitud a tres cambios autorizados del proyecto y repetir la comprobación humana antes de aceptar:
   ```
   python cierre.py revisar --solicitud Solicitud-proyecto.txt --salida Respuesta-proyecto.txt
   ```
   `--solicitud` y `--salida` solo afectan al paso `revisar`. Sin ellas se usan `Solicitud.txt` y `Respuesta-rodaje.txt`.

`cierre.py contrastar` no lo comprueba todo: en PR-02 solo verifica que la lista de dependencias no esté vacía. La comparación con la lista permitida hay que hacerla a mano (ver [Ficha.md](Ficha.md)).

## Documentación

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Los pasos y las dos tablas de resultados: las propuestas ficticias y los tres cambios del proyecto |
| [Plantilla-PR.md](Plantilla-PR.md) | La lista de revisión de cinco puntos |
| [Cambios.txt](Cambios.txt) | Las tres propuestas ficticias y las reglas del equipo |
| [Solicitud.txt](Solicitud.txt) | La solicitud al agente para las propuestas ficticias |
| [Respuesta-rodaje.txt](Respuesta-rodaje.txt) | La respuesta del agente a las propuestas ficticias |
| [Cambios-proyecto.txt](Cambios-proyecto.txt) | Los tres cambios del proyecto (PR-A, PR-B y PR-C) con sus reglas y diffs |
| [Solicitud-proyecto.txt](Solicitud-proyecto.txt) | La solicitud al agente para los cambios del proyecto |
| [Respuesta-proyecto.txt](Respuesta-proyecto.txt) | La respuesta del agente a los cambios del proyecto. Corresponde a la primera versión de los diffs, la de antes de corregir la tabla de la ficha |
| [Dependencias-candidatas.txt](Dependencias-candidatas.txt) | La dependencia que propone PR-02 (ficticia, no se instala) |

## Código

- [cierre.py](cierre.py): la entrada por línea de comandos (`plantilla`, `revisar`, `contrastar`).
- [agente.py](agente.py): lanza Claude Code en modo no interactivo con solo `Read`, `Glob` y `Grep`.
- [calcular.py](calcular.py): el comando de ayuda que documenta PR-03.
