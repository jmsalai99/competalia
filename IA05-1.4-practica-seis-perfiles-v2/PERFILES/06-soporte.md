# Soporte de segundo nivel · Ticket que se puede reproducir

## Comprueba primero la imprenta

Anota los comandos y el resultado que vería el equipo de soporte. Distingue el precio observado de la regla que debe confirmar negocio.

## Repítelo en tu trabajo

Repite un ticket ficticio con los mismos datos de ejemplo y cambia solo el campo sospechoso. Registra una reproducción y una entrada que funciona.

Guarda esta evidencia. Pasos, versión, resultado visible, diferencia entre los casos y pregunta concreta para el equipo responsable.

- Imprenta (comprobado): pasos que vería soporte, desde la carpeta extraída:
  - `python app.py 100 --plazo normal` → `Presupuesto: 50.00 EUR`
  - `python app.py 100` → `Presupuesto: 70.00 EUR`
  - `python lote.py` → `A-01: 50.00 EUR`, `A-02: 70.00 EUR`

  Todos con código 0. Precio observado: 70 € sin plazo. Regla que debe confirmar negocio: si cobrar como urgente cuando falta el plazo es lo correcto.
- Proyecto o flujo: ticket ficticio del importador de contactos: «Importé a José Núñez con `JOSE.NUNEZ@example.invalid` y me dice DUPLICADO, pero no veo ese contacto». Versión: `importar.py` del commit `554ff9a`, Python 3.15.2. Se reprodujo en una copia de pruebas (guardada en `copias-de-prueba/importacion_contactos/`) con la base ficticia de 2 contactos.
- Entrada normal y salida observada (entrada que funciona): `ticket_funciona.csv` con `José Núñez Peña,jose.nunez.pena@example.invalid,600000001`. Solo cambia el email. `python importar.py ticket_funciona.csv` → `ACEPTADO fila 2: José Núñez Peña`, `Base: 2 -> 3 contactos`.
- Entrada límite y salida observada (reproducción): `ticket_reproduce.csv` con `José Núñez Peña,JOSE.NUNEZ@example.invalid,600000001`. `python importar.py ticket_reproduce.csv` → `DUPLICADO fila 2: JOSE.NUNEZ@example.invalid ya existe, se omite`, `Base: 2 -> 2 contactos`. El mismo lote contra una base vacía da `ACEPTADO`. La causa es la base, no las mayúsculas por sí solas: la base ya tiene `jose.nunez@example.invalid` en la línea 2.
- Archivo, función o pantalla que explica la diferencia: `importar.py:16-17` (`clave` compara el email con `strip().lower()`) e `importar.py:47` (las claves de la base). El mensaje de `importar.py:59` repite el email tal como venía en el lote, en mayúsculas, y no dice qué contacto de la base coincide. Por eso el usuario no lo encuentra al buscarlo con esa grafía.
- Qué dijo el agente y qué pudiste verificar: explicó la comparación sin distinguir mayúsculas, dio la misma reproducción y la misma entrada que funciona, y señaló que el mensaje muestra el email del lote. Citó `importar.py:6,16-17,47,59,62`. Todo se confirmó al ejecutar. No hubo afirmaciones falsas.
- Decisión pendiente y persona que puede confirmarla: pregunta concreta para el equipo responsable del importador: «¿Queréis que el mensaje DUPLICADO muestre el contacto existente con el que coincide (por ejemplo, `ya existe como jose.nunez@example.invalid`)? Así el usuario lo encontraría sin abrir un ticket. ¿Confirmáis que un email que solo cambia en mayúsculas debe tratarse siempre como el mismo contacto?»
- Tiempo y correcciones: manual de 15:42:52 a 15:42:54 (menos de 1 min). Asistido: el agente compartido (unos 37 s) más el contraste. Correcciones: 0.
