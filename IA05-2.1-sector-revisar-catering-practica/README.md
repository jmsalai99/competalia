# IA05 2.1 · El punto crítico de tu sector en la lista de revisión

Una propuesta de cambio ficticia de catering guarda las modificaciones de pedido. En su primera versión, si la modificación llegaba sin comensales, la propuesta guardaba 0, pero la regla de negocio exige conservar el pedido existente. La práctica reproduce el fallo, lo convierte en un punto de la lista de revisión que cita su fuente, corrige el borrador y luego aplica el método a un caso de tu sector. El script no abre ninguna PR, no instala paquetes ni escribe archivos.

## Qué hay que hacer

1. Leer la fuente, que es la regla de negocio:
   ```
   python sector.py fuente
   # F1 · Regla ficticia de catering v1, línea 2.
   # Si la modificación no indica comensales, conserva el pedido existente.
   # Pedido original P-018: 12 comensales.
   ```
2. Comparar la propuesta con la regla, con el valor habitual (8) y con el vacío:
   ```
   python sector.py comparar
   # Entrada '8': propuesta 8; según F1 8; COINCIDE.
   # Entrada '': propuesta 12; según F1 12; COINCIDE.
   ```
   Con 8 no se nota la diferencia: el fallo solo aparecía con la entrada vacía. En la primera versión, `int(entrada or 0)` convertía el vacío en 0 y la salida era `Entrada '': propuesta 0; según F1 12; DISCREPANCIA.` El borrador ya está corregido: con un campo vacío conserva el pedido.
3. Ver la decisión y llevar el punto a la lista de revisión:
   ```
   python sector.py decision
   # Lista de revisión: comprueba campos vacíos antes de guardar una modificación.
   # Fuente: F1, línea 2. Reproducción: python sector.py comparar
   # Decisión: cambios aplicados. Con la entrada vacía, el borrador conserva 12 comensales; falta que una persona acepte.
   ```
   La decisión de la revisión fue pedir cambios, porque el borrador convertía 12 comensales en 0. El punto ya está en la [plantilla de pull request](../.github/pull_request_template.md) como «Campos vacíos frente a cero».
4. Escoger un caso de tu sector, pedir otra lectura del borrador y de la fuente, y rellenar la tabla «Mi caso» de [Ficha.md](Ficha.md).

## Pendiente

- Una persona tiene que aceptar la corrección del borrador después de comprobar `python sector.py comparar`.
- Hay que decidir si en la empresa el 0 tiene un significado válido (por ejemplo, anular el pedido). Si lo tiene, hay que escribirlo de forma expresa, citar dónde está definido y probar por separado el vacío y el 0. Lo decide el responsable del negocio.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Los pasos, los puntos que se pueden sustituir según el perfil y la tabla «Mi caso» |
| [sector.py](sector.py) | Los pasos `fuente`, `comparar` y `decision`. `propuesta` es el borrador y `esperado` es la regla F1 |
