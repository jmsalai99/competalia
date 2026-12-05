# Comparación manual y asistida · revisión

Fuentes: «Comparacion-manual-y-asistida.xlsx» (pestañas Ejemplo y Mi práctica),
«original/Ficha.md» y la salida de `python comprobar.py base` / `candidata`.

## 1. Comprobación de las cuatro filas del resumen (pestaña Ejemplo)

He recalculado cada fila a mano a partir de las filas 5-12 y he comparado el resultado con el que guardan las fórmulas de C23:G26.

| Método | Dificultad | Casos | Muestra | Total min | Aceptados | Correcciones | Min/aceptado | ¿Coincide? |
|---|---|---|---:|---:|---:|---:|---:|---|
| Manual | Normal | M1, M2 | 2 | 3+4 = 7 | 2 | 0 | 3,5 | Sí |
| Asistido | Normal | A1, A2 | 2 | 2+2 = 4 | 2 | 0 | 2 | Sí |
| Manual | Excepción | M3, M4 | 2 | 6+5 = 11 | 2 | 1 | 5,5 | Sí |
| Asistido | Excepción | A3, A4 | 2 | 7+4 = 11 | 1 | 1 | 11 | Sí |

- El tiempo de A3 (7 min) cuenta aunque el intento acabó rechazado («Cambió el plazo, rehacer a mano»), como pide el LEEME.
- La regla «sin aceptados → tiempo vacío» está implementada. G23 es `IF(E23=0,"",D23/E23)`, y G24:G26 son iguales para su fila.

## 2. Lo que la hoja no controla (afecta a Mi práctica)

Las fórmulas son correctas, pero dejan fuera filas sin avisar:

- Una fila sin **Caso** (columna C) no cuenta, por el criterio `$C$5:$C$20,"<>"`.
- Una fila con **Método** o **Dificultad** mal escritos tampoco cuenta. Por ejemplo, «Excepcion» sin tilde o «Asistido » con un espacio al final. Las celdas no tienen lista desplegable.
- **Aceptado** admite cualquier número. Un «2» inflaría los aceptados. Un «sí» o un «1» escrito como texto no da error: SUMIFS lo ignora y lo cuenta como 0, así que un intento aceptado figuraría como rechazado.
- Solo se suman las filas 5 a 20 (16 intentos).

Control rápido: la suma de la columna **Muestra** (C23:C26) debe ser igual al número de intentos registrados.

## 3. Lectura del ejemplo ficticio

- **Normal:** el método asistido acepta 2 de 2 casos con 2 min por aceptado; el manual, 3,5 min. Es más rápido y no ha necesitado correcciones.
- **Excepción:** el método asistido necesita 11 min por aceptado y el manual, 5,5. Las dos excepciones con incidencia tienen que ver con el plazo. M3 (H9: «Plazo vacío, comprobar urgente») necesitó una corrección. A3 (H11: «Cambió el plazo, rehacer a mano») se rechazó.
- **Inferencia, no dato:** relaciono A3 con el fallo de `candidata` en `test_plazo_vacio` (da 50 EUR y la prueba espera 70 EUR), pero H11 no dice «plazo vacío». Es la regla de plazo que la ficha de la imprenta pide confirmar con negocio, y la relación queda por comprobar.
- **Límite de la evidencia:** solo hay 2 casos por combinación. Basta para decidir un piloto, no para generalizar.

## 4. Decisiones (ejemplo ficticio)

Hay dos decisiones distintas:

**A. Cambio de código (`candidata`): detener.** Coincide con original/Ficha.md. `comprobar.py candidata` falla en `test_plazo_vacio`. Antes de cualquier uso de `candidata`, negocio debe confirmar el plazo por defecto y la prueba tiene que pasar.

**B. Método de trabajo: corregir una excepción.**
- **Decisión:** piloto asistido solo para los casos de dificultad Normal. **Todas** las excepciones, no solo las de plazo, siguen por el procedimiento manual. En el ejemplo, el asistido tarda el doble en Excepción (11 frente a 5,5 min por aceptado), aunque A4 se aceptara.
- **Evidencia:** filas 23-26 de Ejemplo (G23 = 3,5 frente a G24 = 2; G25 = 5,5 frente a G26 = 11) y los casos M3 y A3 (H9, H11).
- **Alcance del piloto (propuesta, por confirmar):** los próximos 4 pares manual-asistido de dificultad Normal, con la misma fuente y el mismo criterio de aceptación, registrados en Mi práctica.
- **Condición para detener el piloto:**
  - un caso Normal asistido se rechaza;
  - los minutos por aceptado del asistido en Normal superan a los del manual medido **en el mismo piloto**, no a los 3,5 fijos del ejemplo;
  - una excepción entra por el método asistido.
- El procedimiento manual sigue disponible durante todo el piloto.

## 5. Mi práctica

Está pendiente: tienes que registrar tus propios intentos, al menos uno manual y uno asistido de cada dificultad, con el mismo tipo de fuente y el mismo criterio de aceptación. Cuando los tengas, aplica el control del apartado 2 y repite los apartados 3 y 4 con tus cifras.

## 6. Segunda lectura

La hizo un revisor independiente, que solo usó el xlsx, LEEME.md y la carpeta `original`, y volvió a ejecutar `comprobar.py` sobre una copia. Veredicto: **corregir**.

- Confirmó las cifras de las cuatro filas del resumen, que el tiempo de A3 cuenta aunque se rechazara, las limitaciones de las fórmulas (no hay validación de datos en ninguna hoja) y el fallo de `candidata`.
- Objeciones, todas ya corregidas en este documento:
  1. El vínculo entre A3 y el plazo vacío no tiene fuente: H11 no lo dice. Ahora figura como inferencia.
  2. La fórmula estaba citada de forma abreviada. Ahora está literal.
  3. Un «sí» en Aceptado no infla el resultado: cuenta como 0. Matizado.
  4. Se mezclaban dos decisiones. Ahora están separadas: código (detener) y método (corregir una excepción).
  5. Se limitaba lo manual a las «excepciones de plazo». Ahora lo manual cubre todas las excepciones.
  6. Faltaban el alcance del piloto y una referencia de minutos concreta. Ahora se proponen.
- Resultado tras corregir: se mantienen las decisiones A (detener `candidata`) y B (piloto asistido solo en Normal). El alcance del piloto es una propuesta y Mi práctica sigue vacía.
