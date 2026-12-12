# Ficha de segunda lectura · Añadir un proyecto al repositorio

Destinatario y situación: un compañero que añade su primera carpeta de proyecto y
solo dispone de las instrucciones escritas. Probado en PowerShell (Windows), en un
clon limpio de `main` (e0dcb4a), con la carpeta ficticia `IA05-9.9-ejemplo-practica`.

## Versión anterior: «Contribuir», en el README principal

| Instrucción | Qué copié | Salida que obtuve | Aclaración que necesité |
| --- | --- | --- | --- |
| «Trabaja en una rama» | Nada: no da ningún comando | — | Cómo se llama la rama y desde dónde sale |
| «Créale un `README.md`» | Nada: se hace en el editor | Archivo creado | Ninguna |
| «Añádela a este índice» | Nada: se hace en el editor | — | En qué tabla va, qué columnas lleva y cómo comprobarlo |

Instrucciones ejecutables sin aclaración / comprobadas: 1 / 3. Abrir la pull
request no se ha probado.

## Versión propuesta: [Procedimiento-nuevo-proyecto.md](Procedimiento-nuevo-proyecto.md)

| Instrucción | Qué copié | Salida que obtuve | Aclaración que necesité |
| --- | --- | --- | --- |
| 1. Crear la rama | `git switch main`, `git pull`, `git switch -c IA05-9.9-ejemplo-practica` | `Switched to a new branch` (código 0 en los tres) | Ninguna |
| 2. Crear el README de la carpeta | `Test-Path IA05-9.9-ejemplo-practica\README.md` | `False` antes de crearlo, `True` después | Ninguna |
| 3. Añadir la fila al índice | La fila de ejemplo, en una tabla nueva | Fila añadida | Ninguna |
| 4. Buscar carpetas sin enlace | El comando `Get-ChildItem` del paso 4 | La carpeta ficticia aparece antes de añadir la fila y no aparece después | Ninguna |
| 5. Revisar los archivos | `git status --short` | `M README.md` y `?? IA05-9.9-ejemplo-practica/` | Ninguna |

Instrucciones ejecutables sin aclaración / comprobadas: 5 / 5. El paso 6 (commit y
pull request) no se ha probado.

Límite: lo ha probado Claude, que también redactó la propuesta. Falta que lo repita
otra persona.

| Afirmación original | Resumen | Evidencia verificable | ¿Conserva el significado? |
| --- | --- | --- | --- |
| «Si añades una carpeta de proyecto nueva, créale un `README.md` y añádela a este índice» | «Un proyecto nuevo necesita su propio `README.md` y una fila en el índice de la raíz» | Pasos 2 y 4: ambas comprobaciones fallan si falta el archivo o la fila | Sí: mantiene la condición «nuevo» y los dos requisitos |
| Paso 4: «La tuya no debe aparecer» | «Si la carpeta aparece en la comprobación del paso 4, falta su enlace: añádelo antes de abrir la pull request» | La carpeta ficticia aparece sin fila y desaparece con ella | Sí |

Afirmaciones conservadas / revisadas: 2 / 2

Decisión y motivo: propuesta, adoptar el procedimiento nuevo. La versión anterior no
permite detectar que falta un enlace. Falta la aprobación del responsable.

## Nota de versión

- Qué fallaba en la versión anterior: no daba comandos ni comprobaciones. Caso real:
  `IA05-2.4-segunda-lectura-y-entrega-plantilla` llegó a `main` sin fila en el índice.
  La fila se ha añadido después.
- Qué cambia: se añaden comandos copiables, el nombre de la rama, el formato de la
  fila y dos comprobaciones. Los requisitos son los mismos. Que la rama se llame
  igual que la carpeta es la costumbre de las últimas PR (16, 17 y 18), no una norma
  escrita.
- Dónde está la versión anterior: en la sección «Contribuir» del
  [README principal](../README.md), sin modificar.
- Qué queda aprobado y con qué evidencia: nada todavía. La evidencia de la propuesta
  es 5 / 5 instrucciones y 2 / 2 afirmaciones.
- Qué debe comprobar el responsable antes de extenderlo: que otra persona lo sigue
  sin preguntar, incluido el paso 6; si acepta la norma para el nombre de la rama; y
  si las ocho carpetas antiguas sin `README.md` se quedan como están.
