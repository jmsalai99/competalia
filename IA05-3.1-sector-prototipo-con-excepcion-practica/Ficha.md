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
| | | | | |
