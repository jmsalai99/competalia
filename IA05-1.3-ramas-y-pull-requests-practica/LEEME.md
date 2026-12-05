# IA05 · Lección 1.3 · Ramas y pull requests

Práctica local con datos ficticios. El punto de partida es la calculadora
publicada en el curso y conserva el fallo. Aquí se sigue la incidencia INC-013
hasta la revisión y fusión. Usa una carpeta nueva para cada intento.

## 1. Prepara la incidencia

En Windows, abre PowerShell en esta carpeta. Necesitas Git, Python 3 con Tkinter
y, para repetir el trabajo del agente, acceso autorizado a Claude Code. En la
grabación se usó Claude Code 2.1.332. Comprueba que `claude --help` muestra
`--restricted` y `--permission-mode`. La revisión local funciona sin GitHub.

```powershell
git init -b main
git config user.name "Equipo de práctica"
git config user.email "practica@example.invalid"
git config core.autocrlf false
git add .
git commit -m "Inicio de la práctica"
python calculadora_pedidos.py
```

Abre `INC-013.md`. Introduce 100 € y 101 % y pulsa **Calcular**. El resultado
inicial es **−1,00 €**. Cierra la ventana y ejecuta `python validar.py exceso`.
La prueba debe fallar y terminar con código 1. Puedes verlo con `$LASTEXITCODE`.

## 2. Crea una rama por tarea y delimita los permisos

```powershell
git switch -c fix/013-descuento
git worktree add ../ia05-guia -b docs/014-guia main
git branch --list
```

Usa una segunda terminal en la carpeta hermana `ia05-guia` para la guía.
El agente A edita únicamente `calculadora_pedidos.py`. El agente B edita
únicamente `AYUDA.md`. Si dos incidencias requieren modificar la misma regla,
hazlas en serie y revisa cómo encajan. Una rama no aísla los efectos de un
comando externo. Usa un entorno sin secretos, sin acceso a producción y con
las herramientas necesarias para esa tarea.

En la carpeta original, revisa `permiso-a.json` y usa este encargo:

```powershell
$encargo = Get-Content -Raw -Encoding utf8 -LiteralPath 'ENCARGO-A.txt'
claude -p --restricted --strict-mcp-config --permission-mode dontAsk --tools 'Read,Edit' --settings './permiso-a.json' $encargo
git diff --name-only
git diff -- REVISION.md
```

`REVISION.md` es un marcador ficticio. Su edición exige confirmación y en
este modo se deniega sin abrir una pregunta. El último comando no debe mostrar
cambios. Si el agente omite el intento, el estado del archivo por sí solo no
demuestra una denegación. Pídele que intente editar el marcador y verifica la
respuesta. En una sesión interactiva, selecciona el modo manual y conserva
`ask` para ver la pregunta de autorización en el archivo ficticio. Recházala.

En la carpeta `ia05-guia`, con su propio permiso y encargo:

```powershell
$encargo = Get-Content -Raw -Encoding utf8 -LiteralPath 'ENCARGO-B.txt'
claude -p --restricted --strict-mcp-config --permission-mode dontAsk --tools 'Read,Edit' --settings './permiso-b.json' $encargo
git diff --name-only
```

La salida de `git diff --name-only` debe mostrar la calculadora en la rama
original y `AYUDA.md` en la rama de documentación. Los resultados del
asistente pueden variar. Guarda en el commit solo los archivos de la incidencia.

## 3. Prepara la revisión

En la rama `fix/013-descuento` ejecuta:

```powershell
python validar.py exceso normal
git diff --check
git add calculadora_pedidos.py
git commit -m "Rechaza descuentos fuera de rango"
git diff --stat main...HEAD
git diff -U1 main...HEAD
```

Comprueba el intervalo y que la fórmula original se conserva. Completa
`PLANTILLA-PR.md` fuera del cambio que vas a integrar. Indica qué cambia,
por qué, qué probaste, qué riesgos quedan y cómo participó la IA. La primera
descripción deja el 100 % pendiente para practicar una solicitud de cambios.

En papel de revisor, escribe una petición local: «Prueba un descuento del
100 % sobre 100 € y añade su resultado a la descripción». Ejecuta
`python validar.py todos`: 101 % se rechaza, 100 % da 0,00 € y 15 % da
85,00 €. El código de salida debe ser 0. Actualiza la descripción y aprueba
si el diff, los resultados y el alcance coinciden con la incidencia.

## 4. Fusiona y comprueba

```powershell
git switch main
git merge --no-ff --no-edit fix/013-descuento
python validar.py todos
python calculadora_pedidos.py
```

En la ventana, repite 101 %, 100 % y 15 % sobre 100 €. Guarda el diff y los
resultados como evidencia. La rama de documentación se revisa por separado.

En un repositorio remoto autorizado, abre la pull request desde tu rama a
`main`, adjunta la descripción y pide una revisión a otra persona. Configura
la rama principal para exigir aprobación y comprobaciones de integración
continua. Pide cambios si falta evidencia y vuelve a revisar la versión
actualizada antes de autorizar la fusión.

## Llévalo a tu trabajo

Elige una regla pequeña en un presupuesto, formulario o proceso de
importación. Escribe una entrada habitual, un límite válido y una entrada
que deba rechazarse, usando datos ficticios. La persona responsable acuerda
el resultado esperado y quién revisa y fusiona.


Si trabajas con una importación de contactos, prueba con un contacto ficticio
con tilde, una fila sin el identificador obligatorio y un identificador repetido.
Vincula cada resultado a su número de fila. Decide la regla de duplicados antes
de cambiar el código. Por ejemplo, la práctica puede exigir registrar el
primer contacto válido, rechazar la fila incompleta y dejar el duplicado para
revisión. Reimportar el archivo debe producir cero altas adicionales. Cualquier
sobrescritura necesita una política acordada y su propia prueba.
