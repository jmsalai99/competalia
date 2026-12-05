## Qué cambia

<!-- Proyecto o proyectos afectados y archivos modificados. -->

## Por qué

## Cómo se ha comprobado

<!-- Comandos ejecutados y resultado. -->

## Documentación

- [ ] He revisado el `README.md` de cada proyecto afectado y lo he actualizado si cambian los comandos, los resultados, los pendientes o los archivos.
- [ ] Los documentos nuevos están enlazados desde el `README.md` de su proyecto.
- [ ] Si hay una carpeta de proyecto nueva, tiene su propio `README.md` y aparece en el índice de la raíz (`README.md`).

## Seguridad y datos

- [ ] No hay secretos, claves de API, tokens ni contraseñas en el código, los logs, la documentación ni el historial de commits.
- [ ] Los ejemplos usan datos ficticios (correos `@example.invalid`). No hay nombres, correos, teléfonos ni rutas personales reales.

## Lista de revisión

<!-- Para quien revisa. Cada punto debe poder comprobarse, no solo opinarse. -->

- [ ] **Regla, fuente y umbral:** la PR cita la regla que aplica, dónde está escrita y el valor límite (por ejemplo, «descuento desde 10 unidades inclusive, según la política del equipo»).
- [ ] **Campos vacíos frente a cero:** si una modificación llega con un campo vacío, el cambio aplica lo que dice la fuente y no lo convierte en 0 sin avisar. Se prueban el valor habitual y el vacío (por ejemplo, «sin comensales se conserva el pedido: P-018 sigue con 12», según F1, línea 2, de la regla ficticia de catering v1; reproducción: `python sector.py comparar` en `IA05-2.1-sector-revisar-catering-practica`). Si el 0 tiene un significado válido en el negocio, la PR lo escribe de forma expresa, cita dónde está definido y prueba los dos casos por separado: vacío y 0.
- [ ] **Archivos y dependencias permitidos:** solo cambian los archivos previstos y no entra ninguna dependencia que no esté autorizada.
- [ ] **Pruebas reproducibles:** los comandos de «Cómo se ha comprobado» se pueden volver a ejecutar y dan el mismo resultado.
- [ ] **Comentarios útiles:** cada comentario de revisión (humano o de IA) aporta evidencia, el efecto que tiene y una petición concreta. Los que no la aportan no cuentan para decidir.

| Comentario | Cómo se confirmó | ¿Útil? |
| --- | --- | --- |
| | | |

## Decisión humana

<!-- La toma una persona después de comprobar la evidencia, no el agente de revisión. -->

- [ ] Aceptar
- [ ] Corregir (pedir cambios)
- [ ] Detener

## Pendiente

<!-- Decisiones abiertas y quién debe tomarlas. -->
