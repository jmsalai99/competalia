# Diez casos para decidir cobertura

| Caso | Entrada | Criterio |
| --- | --- | --- |
| 1 | -1 unidad, 10 EUR | Rechazo definido |
| 2 | 9 unidades, 10 EUR | 90 EUR, sin descuento |
| 3 | 10 unidades, 10 EUR | 90 EUR, descuento incluido |
| 4 | 12 unidades, 10 EUR | 108 EUR, caso validado ya |
| 5 | 11 unidades, 10 EUR | 99 EUR por la regla del descuento |
| 6 | 0 unidades | Confirmar si el almacén admite un pedido vacío |
| 7 | Cantidad con decimales | Confirmar cómo comunica el rechazo la interfaz |
| 8 | Precio vacío | Confirmar mensaje y formato de error |
| 9 | Precio con más de dos decimales | Confirmar política de redondeo comercial |
| 10 | Cantidad extremadamente grande | Confirmar máximo operativo |
