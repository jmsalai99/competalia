# IA05 2.1 · Ficha de revisión de un descuento

1. Extrae el ZIP y abre una terminal en la carpeta extraída. Requiere Python 3.
2. Lee Fuentes.txt y pega el contenido de Solicitud.txt y Fuentes.txt en tu asistente autorizado. Guarda su respuesta. Si no tienes asistente, redacta los tres campos tú.
3. Contrasta cada resultado con las fuentes. Pide una segunda lectura directa a otra persona.

| Campo | Resultado del borrador | Fuente y extracto literal | Tipo | Contraste | Estado |
| --- | --- | --- | --- | --- | --- |
| Umbral | 10 unidades inclusive | F1: «10 % de descuento desde 10 unidades inclusive» | Literal | `base/pedidos.py` usa `MINIMO = 10` (coincide). `pedidos.py` usa `MINIMO = 5` (contradice F1) | Correcto |
| Pedido A | 80,00 EUR = 8 × 10,00 EUR, sin descuento (8 < 10) | F2: «Pedido A: 8 unidades a 10,00 EUR»; F1: umbral de 10 | Cálculo | Base: `total_eur 80.00` (coincide). Propuesta: `total_eur 72.00` (aplica un 10 % que F1 no permite) | Correcto |
| Momento del redondeo | Pendiente: al final o por unidad | F3: «La ficha de negocio no define en qué momento redondear» | Pendiente | `comparar_redondeo.py` con el pedido B: 0,45 EUR redondeando al final y 0,40 EUR por unidad | Correcto (pendiente respaldado) |

Campos respaldados: 3 de 3. Afirmaciones inventadas o incorrectas: 0.
Cuenta «pendiente» como correcto cuando la fuente sostiene que la regla queda abierta y no rellenas el dato.

Decisión (aceptar, corregir o detener): Corregir. La propuesta debe volver a `MINIMO = 10`.
Evidencia principal: F1 («desde 10 unidades inclusive») y las salidas del pedido A: 80.00 en la base y 72.00 en la propuesta.
Persona responsable de resolver el requisito pendiente: Negocio o producto, que debe decidir cuándo redondear.
Segunda lectura (fuente y campo): Pendiente. Debe hacerla otra persona o una sesión nueva.

## Comprueba

    python base/pedidos.py 8 10.00
    python pedidos.py 8 10.00
    python comparar_redondeo.py

La base devuelve 80 EUR. La propuesta devuelve 72 EUR. Con 10 unidades a 0,05 EUR, redondear al final da 0,45 EUR y redondear el precio descontado de cada unidad primero da 0,40 EUR usando redondeo al par. Hace falta confirmar la política con negocio. Si Windows no reconoce python, usa py -3.

## Variación

Prueba 9 cajas a 1,25 EUR. Con F1, el resultado debe ser 11,25 EUR sin descuento. Aplica la misma ficha a una regla de cobro de tu equipo con datos ficticios.
