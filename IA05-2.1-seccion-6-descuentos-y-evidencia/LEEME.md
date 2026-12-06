# IA05 2.1 · Sección 6 · Revisa un descuento con evidencia

[Abre el laboratorio de la lección 2.1 en Moodle](https://competalia.com/campus/mod/page/view.php?id=12796#l21_laboratorio_56h)

Decide si una propuesta de descuento está lista para incorporarse.
Necesitas Python 3 y un editor de texto. Usa los datos ficticios del ZIP.

## 1. Contrasta el borrador con los originales

Abre `Fuentes.txt`, `Solicitud.txt` y `Plantilla.md`. Pide los tres campos
de la solicitud a un asistente autorizado o elabora el borrador tú.
Conserva la expresión «desde 10 unidades inclusive» y referencia F1, F2 y F3
por separado. En una terminal abierta en esta carpeta, ejecuta:

```text
python base/pedidos.py 8 10.00
python pedidos.py 8 10.00
python comparar_redondeo.py
```

En Windows puedes usar `py -3` si `python` no funciona.

| Campo solicitado | Resultado contrastado | Qué lo sostiene |
| --- | --- | --- |
| Umbral | 10 unidades inclusive | Literal de F1. |
| Pedido A | 80,00 €: 8 × 10,00 €, sin descuento | F1 y F2. La propuesta devuelve 72,00 €. |
| Momento del redondeo | Pendiente | F3 deja abierta la decisión. Con el pedido B, los dos procedimientos del ejemplo dan 0,45 € y 0,40 €. |

F1–F3 no indican fecha ni versiones. Tampoco fijan el orden con otros
ajustes de precio. Pregunta si hay otros ajustes y qué orden deben
seguir antes de extender la revisión. Los importes de la práctica usan
redondeo al par para ilustrar la diferencia entre redondear al final o por
unidad. El experimento no acredita una política aprobada.

## 2. Haz una segunda lectura independiente

Usa `02-segunda-lectura.md`. Otra persona o una sesión nueva revisa el
borrador junto con las fuentes numeradas y las salidas. Debe localizar el
motivo del error confirmado y la decisión que sigue pendiente.

Registra el indicador en `03-indicador-y-cierre.md`. La respuesta modelo de
la tabla obtiene **3 de 3 campos correctos con evidencia (100 %)**. La
muestra son 3 campos solicitados. Un pendiente explícito respaldado por F3
cuenta como correcto. Si el mismo borrador afirmara sin fuente que
«siempre se redondea por unidad», obtendría **2 de 3 (66,7 %)** y tendría
1 afirmación inventada. Es una puntuación sobre el borrador, no una
medición de calidad del programa ni una mejora real en la empresa.

Decisión del ejemplo: pedir que se corrija el umbral. Negocio debe
confirmar cuándo redondear y, si aplica, el orden de otros ajustes.

## 3. Comprueba una variante y deja un cierre

Ejecuta `python base/pedidos.py 9 1.25` y `python pedidos.py 9 1.25`.
La base da 11,25 €. La propuesta da 10,12 €. Explica la diferencia con
F1 sin decidir el redondeo de casos futuros. Guarda tu decisión y completa
las tres líneas de transferencia en la ficha de cierre.

Si quieres practicar el contraste de versiones, abre
`04-versiones-ficticias-opcional.md`. Ese caso usa fuentes distintas.
