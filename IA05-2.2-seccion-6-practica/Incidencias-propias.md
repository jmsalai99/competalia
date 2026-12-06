# Paso 6 · Seis incidencias propias (descuento por volumen)

Son seis incidencias ficticias sobre la misma lógica que `comprobar_descuento.py`: un 10 % de descuento desde 10 unidades (con las 10 incluidas) y el rechazo de las cantidades negativas. El redondeo y el orden de los descuentos siguen sin definir. Los importes se han calculado con la función `total_sin_redondear` del propio script.

**Guía.** Se usa `Guia.tsv` sin cambios:

- **Prueba:** umbral exacto o rechazo definido.
- **Sin aviso:** pedido rutinario con una salida ya especificada.
- **Pendiente:** falta una respuesta de negocio. Tiene prioridad sobre las otras dos etiquetas.

**Regla piloto.** Es la de `Empieza-aqui.md`: si falta la política aplicable, se marca Pendiente; si la cantidad es negativa o mayor que diez, Prueba; en los demás casos, Sin aviso.

| ID | Incidencia | Importes (anterior / propuesta) | Mi clasificación | Explicación | Regla piloto | Contraste |
| --- | --- | --- | --- | --- | --- | --- |
| G | 11 unidades a 10,00 EUR | 110,00 / 99,00 EUR | Sin aviso | Pedido habitual por encima del umbral. El 10 % ya está definido y el importe no necesita redondeo. | Prueba | **Aviso de más**: la regla marca cualquier cantidad mayor que 10. Según la guía, por encima del umbral con la tarifa normal corresponde Sin aviso. |
| H | 10 unidades a 2,50 EUR (**justo en el límite**) | 25,00 / 22,50 EUR | Prueba | Cubre el umbral exacto: con 10 unidades ya se aplica el descuento, porque el límite incluye las 10. El importe es exacto, sin redondeo. | Sin aviso | **Omisión**: la regla usa «mayor que diez» y deja fuera el límite. |
| I | 9 unidades a 12,00 EUR | 108,00 / 108,00 EUR | Sin aviso | Pedido rutinario por debajo del umbral. Debe conservar su total con o sin el cambio. | Sin aviso | Acuerdo |
| J | -3 unidades | Rechazo: «cantidad negativa» | Prueba | Hay una regla de rechazo definida: el script lanza `ValueError`. | Prueba | Acuerdo |
| K | 0 unidades a 10,00 EUR | 0,00 / 0,00 EUR | Pendiente | Solo está definido el rechazo de las cantidades negativas. Nadie ha decidido si un pedido vacío se acepta con importe 0 o se rechaza. Que el script devuelva 0,00 EUR describe su comportamiento, no una decisión. | Pendiente | Acuerdo. Pregunta a elevar: ¿se admite un pedido de 0 unidades? Decide producto. |
| L | 15 unidades a 0,33 EUR | 4,95 / 4,455 EUR sin redondear | Pendiente | Falta la política de redondeo y cambia el importe: 4,46 EUR redondeando la mitad al par y 4,45 EUR redondeando hacia abajo. Pendiente tiene prioridad sobre Sin aviso. | Pendiente | Acuerdo. Pregunta a elevar: ¿cómo se redondea a céntimos y en qué paso? Deciden producto y facturación. |

## Registro

| Medida | Resultado |
| --- | --- |
| Tamaño de la muestra | 6 |
| Omisiones | 1/6 (H, la incidencia en el límite) |
| Avisos de más | 1/6 (G) |
| Pendientes | 2/6 (K y L) |
| Coincidencia de etiquetas | 4/6, contando los 2 pendientes |
| Casos con respuesta definida que se clasificaron bien | 2/4 (I y J) |
| Carga de revisión humana | 4/6: los dos desacuerdos y los dos pendientes |

**Conclusión.** Con entradas distintas, la regla piloto falla igual que en la muestra A–F: no detecta el umbral exacto y marca como Prueba los pedidos habituales por encima de él. Para corregirla, el umbral tiene que incluir las 10 unidades (cantidad igual a 10 → Prueba) y las cantidades mayores que 10 con tarifa normal deben ir a Sin aviso. K y L tienen que pasar por producto (y por facturación, en el caso de L) antes de convertirse en pruebas.

**Segunda lectura.** Pendiente. Anota aquí quién la hace, cuándo y qué cambia: __________________
