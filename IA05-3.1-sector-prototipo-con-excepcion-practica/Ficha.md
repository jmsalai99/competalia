# IA05 3.1 · Servicio de tu sector con una excepción

Usa Python 3.11 o posterior. Extrae el ZIP. Para el caso habitual necesitas Claude Code con una sesión autorizada. Prueba con claude --version. Esta práctica no instala dependencias ni usa una clave de API.

1. Ejecuta python sector.py habitual. El modelo clasifica la consulta y el programa muestra el estado que consta en la fuente.
2. Ejecuta python sector.py excepcion. Dos fuentes dan estados distintos. El programa deriva a soporte sin enviar la consulta al modelo.
3. Ejecuta python sector.py registro. Completa la salida segura y pide una segunda lectura antes de decidir qué fuente prevalece.

Usa un caso ficticio y registra entrada, fuente, excepción y responsable.

| Perfil | Variante para practicar |
| --- | --- |
| Backend | Una consulta de estado con un identificador de registro |
| Frontend | Un estado de pantalla con fuente y versión |
| QA | Un caso habitual y un caso límite con resultado esperado |
| DevOps | Un procedimiento autorizado con versionado y responsable |
| Datos | Un campo con catálogo y un registro sin correspondencia |
| Soporte | Un ticket con respuesta trazable y otro que quede pendiente |

| Mi caso | Fuente y versión | Entrada y resultado | Excepción y respuesta segura | Quién valida |
| --- | --- | --- | --- | --- |
| Backend · Consulta de estado del pedido ficticio LO-204 (registro EX-31) | Pedidos v2 y Nota de almacén v1 | Entrada: «¿Cuál es el estado de mi pedido LO-204?». Caso habitual: ruta `pedido`, estado «En tránsito» según Pedidos v2 | Pedidos v2 dice «En tránsito» y Nota de almacén v1 dice «Entregado». El programa se detiene sin llamar al modelo, no confirma la entrega y deja el ticket en revisión de soporte | Persona responsable de soporte, que contrasta el estado. Pendiente de segunda lectura: qué fuente prevalece cuando discrepan |
| Frontend · Pantalla de seguimiento del pedido ficticio LO-204 | Pedidos v2 | Entrada: se abre la pantalla de seguimiento. Resultado: muestra «En tránsito» con la etiqueta «Fuente: Pedidos v2» | Llega un segundo estado de Nota de almacén v1. La pantalla no muestra ninguno de los dos y enseña «Estado en revisión» | Persona responsable de producto |
| QA · Caso habitual y caso límite del pedido ficticio LO-204 | Pedidos v2 y Nota de almacén v1 | Habitual: una sola fuente; resultado esperado, «En tránsito» | Límite: dos fuentes con estados distintos; resultado esperado, DETENER con 0 llamadas al proveedor y derivación a soporte | Persona responsable de QA |
| DevOps · Reinicio del servicio ficticio de pedidos | Procedimiento de reinicio v3 (autorizado) | Entrada: petición de reinicio. Resultado: se siguen los pasos de la v3 y queda anotado quién lo ejecutó | Existe una v4 en borrador con pasos distintos. No se ejecuta ninguna y se escala | Persona responsable de guardia, que autoriza la versión |
| Datos · Campo «estado» de un pedido ficticio | Catálogo de estados v2 | Entrada: registro con estado «En tránsito». Resultado: se asigna el valor del catálogo | Registro con «Devuelto parcial», que no está en el catálogo. No se asigna un valor aproximado y el registro queda marcado como pendiente | Persona responsable del catálogo |
| Soporte · Tickets ficticios EX-30 y EX-31 | Pedidos v2 y Nota de almacén v1 | EX-30: respuesta «En tránsito» citando Pedidos v2, trazable hasta la fuente | EX-31: las fuentes discrepan. Queda pendiente, sin confirmar la entrega al cliente | Persona responsable de soporte |
