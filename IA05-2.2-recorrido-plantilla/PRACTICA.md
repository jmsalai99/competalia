# IA05 · 2.2 · Pruebas que detectan cambios reales

Descomprime el ZIP en una carpeta nueva, abre ahí la terminal y comprueba `python --version` (o `py -3 --version`). Solo necesitas Python 3. Todos los ejemplos son ficticios.

## Especificación entregada por el almacén
Las unidades son enteras. A 10 € cada una, el total de 9 unidades es 90.00, el de 10 es 90.00 y el de 12 es 108.00. La cantidad -1 se rechaza con el mensaje «cantidad negativa». Aplica el diez por ciento de descuento a partir de diez inclusive.

1. Ejecuta `python -m unittest -v`. La única prueba, 12 unidades, pasa.
2. En `pedidos.py` cambia temporalmente `cantidad >= MINIMO` por `cantidad > MINIMO`. Repite la suite. Pasa aunque el límite ha cambiado.
3. Usa solo el contrato para pedir a un asistente casos normales, límite y error. Revisa cada resultado con las reglas. Añade el caso exacto al archivo de pruebas y comprueba que falla: esperaba 90.00 y obtiene 100.00. Añade los de 9 y -1.
4. Restaura la condición original y ejecuta los mismos tests. Ejecuta también `python comprobar_flujo.py`, que lanza el programa real y comprueba el total y el rechazo.
5. Variación: quita temporalmente el rechazo de cantidades negativas. Qué prueba detecta el cambio. Restaura el código y comprueba que pasa.
