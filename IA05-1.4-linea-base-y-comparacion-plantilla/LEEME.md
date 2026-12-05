# IA05 · 1.4 · Laboratorio de línea base

## 1. Comprueba qué resultado debes conservar

Abre original/Ficha.md. En una terminal en la carpeta original ejecuta:
    python comprobar.py base
    python comprobar.py candidata
La candidata fallaba con el plazo vacío: ofrecía 50 EUR cuando la prueba espera 70 EUR.
Negocio confirmó que un pedido sin plazo se presupuesta como urgente (70 EUR),
así que se descartó el cambio y la candidata se corrigió. Además, se añadió una
prueba de plazo urgente. Ahora las dos ejecuciones dan 3 pruebas correctas.

## 2. Haz la comparación

Abre Comparacion-manual-y-asistida.xlsx en Excel. La pestaña Ejemplo contiene
datos ficticios. El trabajo rehecho cuenta aunque el intento acabe rechazado.
En Mi práctica registra un par manual y asistido de cada dificultad. Usa el mismo
tipo de fuente y el mismo criterio de aceptación. Incluye la revisión y lo que
haya sido necesario corregir. Registra el tiempo total de cada intento.

Comprueba las cuatro filas del resumen. Si no aceptas ningún caso, el tiempo por
aceptado queda vacío. Pide otra lectura con las fuentes y deja anotada una
decisión: aceptar un piloto, corregir una excepción o detener el cambio.
Mantén el procedimiento manual disponible mientras se revisan las excepciones.
