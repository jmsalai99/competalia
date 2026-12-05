# Ficha de línea base · Presupuestos de imprenta

## Caso resuelto
- Normal: 50 EUR · python base/app.py 100 --plazo normal
- Plazo vacío: 70 EUR · python base/app.py 100
- Cambio ensayado: plazo vacío pasa a normal.
- Prueba en original: 2 correctas.
- Prueba en candidata: plazo vacío devuelve 50 EUR.
- Decisión: detener. Confirmar el plazo por defecto con negocio.

## Tu caso
Anota la decisión, las entradas, la salida actual, el comando o la fuente y el
resultado que esperas conservar. Usa dos lotes de dificultad, documentación
y criterios equivalentes. Conserva los casos rehechos y cuenta sus minutos.
Pide a otra persona que contraste el borrador con la fuente.

| Dificultad | Método | Muestra | Minutos totales | Aceptados | Correcciones | Minutos por aceptado |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| | Manual | | | | | |
| | Asistido | | | | | |

Minutos por aceptado = minutos totales divididos entre aceptados. Si no
aceptas ninguno, anota «sin aceptados». Registra excepciones, revisión
independiente y decisión (aceptar, corregir o detener). Conserva el método
manual durante el piloto.

## Repite el ejemplo
Requiere Python 3.10 o posterior. Extrae el ZIP y abre una terminal en la
carpeta extraída. Ejecuta los comandos de la ficha y luego:

    python comprobar.py base
    python comprobar.py candidata

La segunda ejecución da un fallo deliberado. La prueba usa los mismos
resultados esperados para ambas copias. El vídeo muestra el control de
regresión. Las mediciones manual y asistida las rellenas con tu propia práctica.
