# Ejemplo · Normalizar referencias sin cambiar sus prefijos

Se extrae la normalización compartida. Los prefijos de tienda y socio deben conservar el comportamiento previo.

Rama local: refactor/referencias. La solicitud se puede preparar con esta descripción y el diff aunque trabajes sin conexión.

## Diff observado

    referencias.py | 7 +++++--
     1 file changed, 5 insertions(+), 2 deletions(-)

## Pruebas observadas

    tienda: ' cr-12 ' -> TD-CR-12
    almacen: ' cr-12 ' -> AL-CR-12
    tienda: 'A4' -> TD-A4
    almacen: 'A4' -> AL-A4
    Relevo: python sector.py verificar. Pendiente: formato de otros canales.

Queda pendiente confirmar el formato de otros canales. Antes de ampliar el cambio, registra ejemplos autorizados y repite la verificación.
