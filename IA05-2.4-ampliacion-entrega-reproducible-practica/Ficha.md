# Ficha de entrega · IA05 2.4

Extrae el ZIP y abre una terminal en esa carpeta. Necesitas Python 3.
1. Abre README-borrador.md y copia el comando en la terminal. Anota el error y señala qué parte no coincide con los argumentos reales.
2. Lee README.md como si lo hubiera escrito otra persona. Copia sus tres comandos. Registra la salida real de cada uno.
3. Pide a otra persona que repita las instrucciones desde una extracción limpia. Registra lo que tuvo que preguntar. Si hay una aclaración imprescindible, incorpórala al README antes de darlo por bueno.
4. Conserva las dos versiones para poder explicar qué cambió y revertir la documentación si hace falta.

| Parte de la entrega | Tu versión |
| --- | --- |
| Situación y destinatario | El equipo de almacén necesita generar etiquetas de pedido siguiendo solo el README, sin ayuda de quien lo escribió. |
| Evidencia exacta y comando | `python pedidos.py etiqueta --almacen AB-12` falla con código 2: `pedidos.py: error: argument canal: invalid choice: 'etiqueta' (choose from 'web', 'almacen')`. `etiqueta` no es un canal y `--almacen` no existe como opción. |
| Corrección propuesta | Poner primero el canal y después la referencia: `python pedidos.py almacen AB-12`. Devuelve `ALM-AB-12` con código 0. |
| Salida esperada y salida real | Coinciden en los tres comandos, todos con código 0 (Python 3.15.2, PowerShell).<br>1. `python pedidos.py web " ab-12 "`: esperada `WEB-AB-12`, real `WEB-AB-12`.<br>2. `python pedidos.py almacen " ab-12 "`: esperada `ALM-AB-12`, real `ALM-AB-12`.<br>3. `python -m unittest -q`: esperadas tres pruebas correctas, real `Ran 3 tests` y `OK`.<br>Entrada diferente: con `cd-34`, `web` devuelve `WEB-CD-34` y `almacen` devuelve `ALM-CD-34`, ambos con código 0. |
| Pendientes y responsable | Repetir las instrucciones con una persona desde una extracción limpia. Responsable: autor de la entrega, con un compañero de práctica (por asignar). Sin comprobar: la alternativa `py -3`. |
| Qué cambió desde el borrador | Se corrigió el comando y se añadieron requisitos, el canal web, las salidas esperadas y las pruebas. Solo cambia la documentación. El borrador y la primera versión del README se conservan en el commit `0627e6d`; la línea de uso se añadió después (commit pendiente). |
| Segunda lectura y aclaraciones | Lectura por una persona: pendiente. Ensayo previo con un agente de IA que solo leyó el README, desde una extracción limpia: 3 instrucciones ejecutadas sin aclaraciones / 3 comprobadas. Dudas no imprescindibles: qué muestra unittest cuando las pruebas pasan y qué cuenta como referencia vacía. Después del ensayo se añadió al README una línea de uso, como mejora opcional. |

Indicador: instrucciones ejecutadas sin aclaraciones / instrucciones comprobadas.
El ejemplo cubre tres instrucciones. Tras comprobar ambos canales y las tres pruebas, el cambio de esta ficha se limita a la documentación.
Para repetirlo en tu trabajo, usa una instrucción que otra persona necesite ejecutar y comprueba también una entrada diferente, por ejemplo cd-34.

Con Claude Code disponible, ejecuta desde la carpeta: `Get-Content Solicitud.txt -Raw | claude -p --tools Read,Glob,Grep`. Lee su propuesta y verifica cada comando antes de usarla.
