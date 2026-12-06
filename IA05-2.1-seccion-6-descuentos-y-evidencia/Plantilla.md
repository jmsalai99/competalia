# IA05 2.1 · Ficha de revisión de un descuento

1. Extrae el ZIP y abre una terminal en la carpeta extraída. Requiere Python 3.
2. Lee Fuentes.txt y pega el contenido de Solicitud.txt y Fuentes.txt en tu asistente autorizado. Guarda su respuesta. Si no tienes asistente, redacta los tres campos tú.
3. Contrasta cada resultado con las fuentes. Pide una segunda lectura directa a otra persona.

| Campo | Resultado del borrador | Fuente y extracto literal | Tipo | Contraste | Estado |
| --- | --- | --- | --- | --- | --- |
| Umbral | | | Literal | | |
| Pedido A | | | Cálculo | | |
| Momento del redondeo | | | Pendiente | | |

Campos respaldados: ___ de 3. Afirmaciones inventadas o incorrectas: ___.
Cuenta «pendiente» como correcto cuando la fuente sostiene que la regla queda abierta y no rellenas el dato.

Decisión (aceptar, corregir o detener):
Evidencia principal:
Persona responsable de resolver el requisito pendiente:
Segunda lectura (fuente y campo):

## Comprueba

    python base/pedidos.py 8 10.00
    python pedidos.py 8 10.00
    python comparar_redondeo.py

La base devuelve 80 EUR. La propuesta devuelve 72 EUR. Con 10 unidades a 0,05 EUR, redondear al final da 0,45 EUR y redondear el precio descontado de cada unidad primero da 0,40 EUR usando redondeo al par. Hace falta confirmar la política con negocio. Si Windows no reconoce python, usa py -3.

## Variación

Prueba 9 cajas a 1,25 EUR. Con F1, el resultado debe ser 11,25 EUR sin descuento. Aplica la misma ficha a una regla de cobro de tu equipo con datos ficticios.
