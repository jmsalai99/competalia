# IA05 1.3 · Sección 6 · Normaliza entradas y comprueba su procedencia

[Abre el laboratorio de la lección 1.3 en Moodle](https://competalia.com/campus/mod/page/view.php?id=12792#l13_laboratorio_56h)

El objetivo es decidir qué pedidos del CSV ficticio pueden pasar al informe en
unidades y cuáles necesitan revisión. Usa Python 3 y un editor de texto.
También puedes abrir los CSV con una hoja de cálculo y no necesitas instalar
paquetes de Python.

## 1. Prepara la decisión

Extrae el ZIP, abre una terminal en la carpeta y consulta `PLANTILLA.md`.
Es el diccionario del ejercicio. Cada caja representa 12 unidades. El cero es
válido en este informe. Una cantidad ausente no equivale a cero. La regla de
duplicados conserva el primer registro válido para un identificador.

Abre `01-analisis-con-evidencia.md`. Formula la decisión y relaciona cada
afirmación con su fila de origen o con una regla del diccionario.

## 2. Ejecuta e interpreta el lote

```text
python normalizar.py
python -m unittest -v
```

En Windows puedes usar `py -3` en lugar de `python`. El primer comando crea
`normalizados.csv` y `revision.csv`. El segundo ejecuta la prueba original
sobre el lote de ejemplo y debe terminar con `OK`.

| Fila física | Resultado del ejercicio | Evidencia |
| --- | --- | --- |
| 2 | Aceptada | 2 cajas × 12 = 24 unidades. Quedan la fila, la cantidad y la unidad originales y la regla. |
| 3 | En revisión por ausencia | La cantidad está vacía y el resultado sigue sin valor. |
| 4 | En revisión por duplicado | P-101 repite el identificador de la fila 2. |
| 5 | En revisión por unidad no admitida | Se conserva 3 kg como entrada. El diccionario no permite convertirla. |
| 6 | Aceptada | 0 unidades es un valor que sí aparece en el CSV. |

El indicador es **2 registros interpretables y trazables de 5 recibidos
(40 %)**. Por separado hay 1 cantidad ausente, 1 duplicado y 1 unidad no
admitida. Hay 0 descartes definitivos: esas 3 filas siguen en revisión.

## 3. Pide una lectura independiente y deja constancia

Entrega el CSV original, el diccionario, los resultados y el borrador a una
segunda persona o a una sesión nueva con un asistente autorizado. Usa
`02-revision-independiente.md`. Por ejemplo, si el borrador atribuye una
equivalencia a los kilos, vuelve al diccionario antes de decidir. La muestra
solo permite aceptar las filas 2 y 6. Lo demás queda pendiente. La persona
responsable de los datos debe confirmar cualquier equivalencia nueva.

Completa `03-cierre-y-transferencia.md` con los recuentos, la decisión y las
tres líneas sobre cómo lo llevarías a tu trabajo.

## Variante

En una copia del ejercicio, añade `P-105,1,cajas` al final de `lote.csv` y
vuelve a ejecutar el normalizador. Busca 12 unidades en la fila física 7.
Comprueba que los tres motivos previos siguen en revisión. Usa el lote
original del ZIP para ejecutar la prueba congelada, que comprueba la muestra
original. Si cambias de fuente, confirma la equivalencia por producto con la
persona responsable antes de convertir unidades.
