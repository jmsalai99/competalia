# IA05 2.1 · Añade a la revisión el punto crítico de tu sector

Extrae el ZIP, abre una terminal aquí y usa Python 3. El caso de catering es ficticio.
1. Ejecuta python sector.py fuente. La ficha de negocio exige conservar el pedido si la modificación no contiene comensales.
2. Ejecuta python sector.py comparar. La propuesta convierte el vacío en cero. El control de negocio exige conservar 12. Con 8, las dos propuestas aceptan 8.
3. Ejecuta python sector.py decision. Incorpora el punto a tu lista de revisión y cita su fuente. Si en tu empresa cero tiene un significado válido, escríbelo expresamente y prueba ambos casos.
4. Escoge un caso de tu sector y pide otra lectura del borrador y la fuente.


## Llévalo a tu puesto

| Perfil | Punto que puedes sustituir |
| --- | --- |
| Backend | Una clave repetida y la política de escritura |
| Frontend | Un campo vacío y el estado del formulario |
| QA | Dos entradas casi idénticas con resultados distintos |
| DevOps | La condición que bloquea un cambio de configuración |
| Ingeniería de datos | Una referencia mal formada y el motivo de rechazo |
| Soporte | Una operación no reproducible y la información que falta |

| Mi caso | Fuente o versión | Entrada habitual y límite | Salida observada | Decisión y responsable |
| --- | --- | --- | --- | --- |
| Una petición de modificación llega sin cantidad: hay que conservar el pedido existente | Pendiente: documento, versión y línea donde está escrita la regla | Habitual: la petición trae una cantidad y se aplica. Límite: la cantidad está vacía y se conserva la del pedido, no se guarda 0 | Pendiente: ejecutar el borrador con las dos entradas | Pendiente: aceptar o pedir cambios, y quién decide si el 0 tiene un significado válido |
