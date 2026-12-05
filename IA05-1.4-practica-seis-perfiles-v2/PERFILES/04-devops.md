# DevOps e infraestructura · Valor opcional de configuración

## Comprueba primero la imprenta

El plazo explícito y el plazo ausente permiten observar cómo se decide el valor predeterminado.

## Repítelo en tu trabajo

En una copia local de un proceso de pruebas, compara la configuración documentada con la misma configuración sin un valor opcional. Usa valores ficticios y registra si inicia o valida la configuración.

Guarda esta evidencia. Resultado y mensaje de la prueba, archivo donde se aplica el valor predeterminado y entorno utilizado.

- Imprenta (comprobado): plazo explícito `--plazo urgente` → `70.00 EUR`. Plazo ausente → `70.00 EUR`. El valor por defecto no lo pone argparse (`app.py:7` no tiene `default`, así que llega `None`). Lo pone `presupuesto.py:2`.
- Proyecto o flujo: valor opcional `--base` del importador de contactos. Uso documentado: `python importar.py LOTE.csv [--base contactos.csv]` (`importar.py:3`). Se ejecutó en una copia local de pruebas (guardada en `copias-de-prueba/importacion_contactos/`) con Windows 10, Git Bash y Python 3.15.2, con datos ficticios. Base de partida: 2 contactos, huella `4603e09a0474`.
- Entrada normal y salida observada: desde la carpeta del importador, `python importar.py peticion_completa.csv --base contactos.csv` → `ACEPTADO fila 2: Marta Ruiz`, `Base: 2 -> 3 contactos`, código 0. La base documentada cambia (huella `67d38c1fb5c4`).
- Entrada límite y salida observada: misma configuración sin `--base`, ejecutada desde otra carpeta vacía → `ACEPTADO fila 2: Marta Ruiz`, **`Base: 0 -> 1 contactos`**, código 0. El programa arranca sin validar nada. Crea en silencio un `contactos.csv` nuevo en la carpeta desde la que se ejecuta (guardado como evidencia en `copias-de-prueba/otra-carpeta/`), y la base real no cambia (sigue con huella `4603e09a0474`). Al comparar con una base vacía, tampoco detectaría duplicados de la base real.
- Archivo, función o pantalla que explica la diferencia: `importar.py:82` tiene `default=Path("contactos.csv")`, una ruta relativa a la carpeta de trabajo y no a la del script. `importar.py:21-22` toma una base inexistente como `[]` sin error. `importar.py:67-68` la crea con cabecera.
- Qué dijo el agente y qué pudiste verificar: predijo que la ruta se resuelve respecto a la carpeta de trabajo, que el programa arranca sin validar, que la salida es `Base: 0 -> N`, que aparece un archivo nuevo y que la base original no cambia. Citó `importar.py:21-22,67-68,82`. Todo se confirmó al ejecutar. No hubo afirmaciones falsas.
- Decisión pendiente y persona que puede confirmarla: quien mantenga el proceso de importación debe decidir si `--base` pasa a ser obligatorio, si se resuelve respecto a la carpeta del script o si el programa avisa o falla cuando la base no existe. Ahora una ejecución desde otra carpeta da un resultado que parece correcto en la salida, pero que no ha tocado la base real.
- Tiempo y correcciones: manual de 15:42:39 a 15:42:41 (menos de 1 min). Asistido: el agente compartido (unos 37 s) más el contraste. Correcciones: 0.
