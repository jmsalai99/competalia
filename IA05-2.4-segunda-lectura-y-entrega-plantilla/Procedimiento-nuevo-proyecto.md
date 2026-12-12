# Añadir un proyecto nuevo al repositorio

Propuesta de mejora de la sección «Contribuir» del [README principal](../README.md),
que sigue vigente y sin cambios.

Requiere Git y PowerShell. Abre la terminal en la raíz del repositorio. El ejemplo
usa una carpeta ficticia, `IA05-9.9-ejemplo-practica`: sustitúyela por la tuya en
todos los comandos. La rama se llama igual que la carpeta.

1. Crea la rama desde `main` actualizada:

        git switch main
        git pull
        git switch -c IA05-9.9-ejemplo-practica

2. Crea la carpeta con sus archivos y un `README.md` propio. Debe responder `True`:

        Test-Path IA05-9.9-ejemplo-practica\README.md

3. En el `README.md` de la raíz, añade una fila a la tabla de su lección. Si la
   lección no tiene tabla, copia el título y la cabecera de otra:

        | [Ejemplo](IA05-9.9-ejemplo-practica/README.md) | De qué trata | [README.md](IA05-9.9-ejemplo-practica/README.md) |

4. Busca carpetas sin enlace en el índice. La tuya no debe aparecer:

        Get-ChildItem -Directory | Where-Object { $_.Name -notlike ".*" -and -not (Select-String -Path README.md -SimpleMatch "($($_.Name)/" -Quiet) } | ForEach-Object { $_.Name }

5. Revisa qué archivos cambian. Solo deben salir `README.md` y tu carpeta:

        git status --short

6. Haz el commit y abre la pull request contra `main`. Rellena la
   [plantilla](../.github/pull_request_template.md), también la parte de secretos y
   datos personales.

## Resumen para relevo

- Un proyecto nuevo necesita su propio `README.md` y una fila en el índice de la raíz.
- Si la carpeta aparece en la comprobación del paso 4, falta su enlace: añádelo antes de abrir la pull request.
