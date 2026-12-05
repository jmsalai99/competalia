# Imprenta de ejemplo · IA05 1.4

Caso ficticio. Se hereda una aplicación que cotiza encargos
de impresión. El equipo quiere decidir qué hacer cuando el
plazo falta. Primero conviene averiguar qué ocurre hoy.

## Documentación del proyecto

| Archivo | Contenido |
| --- | --- |
| [MAPA_PROYECTO.md](MAPA_PROYECTO.md) | El flujo del plazo y el recargo, con referencias, riesgo, evidencia y la decisión pendiente |
| [CLAUDE.md](CLAUDE.md) | Precauciones antes de tocar `app.py`, `presupuesto.py` y `lote.py` |
| [test_presupuesto.py](test_presupuesto.py) | Pruebas de caracterización: 5000 céntimos con plazo normal y 7000 sin plazo. Se ejecutan con `python -m unittest -v` |
| [importacion_contactos/REGISTRO_IMPORTACION.md](importacion_contactos/REGISTRO_IMPORTACION.md) | Registro de pruebas del importador de contactos (la parte «Lleva el método a tu trabajo») |
| [pregunta.txt](pregunta.txt) · [test_encargo.txt](test_encargo.txt) · [transferencia.txt](transferencia.txt) · [practica_final.txt](practica_final.txt) | Los encargos y enunciados que usa la práctica |

Pendiente de negocio: decidir si un pedido sin plazo debe pagar el recargo de 20 EUR (`presupuesto.py:2`).

## Repite la práctica

1. Descomprime el ZIP y abre una terminal en esta carpeta. Necesitas
   Python 3.10+ y Git. En Windows puedes sustituir `python` por `py`.
   Las dependencias del ejemplo son solo de la biblioteca estándar.
2. Trabaja en una copia. Crea la línea base con `git init`,
   `git add .` y `git commit -m "Inicio de la práctica"`.
   Si Git pide identidad, configura un nombre y un correo ficticios
   solo en este repositorio con `git config user.name "Estudiante"`
   y `git config user.email "practica@example.invalid"`.
3. Ejecuta `python app.py 100 --plazo normal`,
   `python app.py 100` y `python lote.py`. Anota los resultados.
4. Si tienes Claude Code, abre `claude` en la carpeta y pega
   `pregunta.txt`. También puedes copiar los tres archivos de
   ejemplo en un asistente que tengas autorizado. Comprueba en el
   código tres afirmaciones: dónde entra el plazo, dónde se aplica
   el recargo y qué otro archivo usa la misma función.
5. Con las salidas delante, pide dos pruebas de caracterización
   para `presupuesto.calcular(copias, plazo)`, que devuelve céntimos.
   Indica que te devuelva un archivo `test_presupuesto.py` con
   `unittest` sin editar la aplicación. Ejecútalo con
   `python -m unittest -v`. Si una prueba falla, reproduce el caso y
   corrige la expectativa solo si contradice la conducta observada.
6. Escribe `MAPA_PROYECTO.md` con el flujo, las referencias revisadas,
   el riesgo, la evidencia y la decisión pendiente. Resume la precaución
   en `CLAUDE.md`. En una rama de trabajo, versiona el mapa, las
   instrucciones y las pruebas. Comprueba con
   `git diff HEAD -- app.py presupuesto.py lote.py` que el programa
   sigue intacto. En tu equipo, comparte estos archivos en una PR.

### Resultados observables

- 100 copias con plazo normal: 50,00 EUR (5000 céntimos).
- 100 copias sin plazo: 70,00 EUR (7000 céntimos).
- El lote reproduce ambas salidas: A-01 y A-02 respectivamente.

El resultado de 70,00 EUR describe la conducta observada. La política
para plazos ausentes queda pendiente de validación con negocio.

### Lleva el método a tu trabajo

En una importación de contactos ficticia, revisa por separado un
contacto acentuado, una fila incompleta y un duplicado al repetir
el lote. Anota qué se informa, qué cambia y qué queda intacto.
Pide al asistente cinco preguntas de incorporación al proyecto y
responde con referencias a código o con una duda pendiente.
