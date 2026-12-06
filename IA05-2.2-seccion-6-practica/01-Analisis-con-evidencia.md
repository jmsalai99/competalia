# Plantilla 1 · Análisis con evidencia

**Decisión a comprobar.** ¿Podemos aceptar que la propuesta añade el descuento sin cambiar resultados que el contrato obliga a conservar?

**Fuentes.** Usa `Guia.tsv` para clasificar, `Plantilla.tsv` para los seis casos y la salida de `python comprobar_descuento.py` para los importes. Cita el ID del caso y el comando o archivo.

| Evidencia observable | Inferencia que conviene comprobar | Duda y responsable |
| --- | --- | --- |
| 9 × 10,00 € da 90,00 € con o sin cambio | Un pedido por debajo del umbral debe conservar su total | Si cambia el umbral, producto debe actualizar el contrato |
| 10 × 10,00 € da 100,00 € en la referencia y 90,00 € con el 10 % de descuento | La propuesta activa el descuento en el límite exacto | Producto confirma que 10 es inclusivo en el escenario |
| 11 × 0,05 € × 0,90 da 0,495 € sin redondear | La política aplicada puede convertirlo en 0,50 € o 0,49 € | Producto y facturación deben fijar la política antes de aprobar el importe |
| Caso propio: | | |

**Encargo editable para el asistente.** Trabaja con [fuentes autorizadas] para decidir [decisión]. Traza los recorridos anterior y propuesto. Comprueba [entradas y resultados observables]. Separa evidencia, inferencias y dudas. Cita el ID o archivo que respalda cada afirmación. Distingue un error confirmado de una regla de negocio pendiente. Devuelve un borrador para revisión humana.

Si añade una cifra sin operación ni fuente, deja pendiente solo esa afirmación y solicita la evidencia.
