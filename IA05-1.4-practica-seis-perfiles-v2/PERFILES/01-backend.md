# Backend · Campo opcional de una solicitud

## Comprueba primero la imprenta

El formulario llama al cálculo con el plazo que recibe. Ejecuta los dos casos de app.py y sigue el parámetro hasta presupuesto.calcular.

## Repítelo en tu trabajo

Usa una petición válida y otra con el mismo contenido sin el campo opcional. Acuerda si debe conservar un valor por defecto, rechazarse o quedar pendiente.

Guarda esta evidencia. Entrada de cada petición, código o resultado, función y línea donde se toma la decisión.

- Imprenta (comprobado): `python app.py 100 --plazo normal` → `Presupuesto: 50.00 EUR`. `python app.py 100` → `Presupuesto: 70.00 EUR`. Recorrido del parámetro: `app.py:7` lo declara opcional y sin `default`, `app.py:9` lo pasa a `calcular`, y `presupuesto.py:2` convierte el ausente en `"urgente"`.
- Proyecto o flujo: importador de contactos (`imprenta-ia05-1.4/importacion_contactos/importar.py`, último cambio en el commit `554ff9a`). Se ejecutó en una copia de pruebas, guardada en `copias-de-prueba/importacion_contactos/`, con base desechable y datos ficticios de `example.invalid`. La «petición» es el lote CSV y el campo opcional es `telefono`. Python 3.15.2, 05/12/2026.
- Entrada normal y salida observada: `peticion_completa.csv` con cabecera `nombre,email,telefono` y fila `Marta Ruiz,marta.ruiz@example.invalid,600000010` → `ACEPTADO fila 2: Marta Ruiz`, `Base: 0 -> 1 contactos`, código 0. Se guarda la fila completa.
- Entrada límite y salida observada: `peticion_sin_telefono.csv` con el mismo contenido, pero con la cabecera `nombre,email`, sin la columna opcional → `ACEPTADO fila 2: Marta Ruiz`, `Base: 0 -> 1 contactos`, código 0. La base se escribe con las tres columnas y el teléfono vacío: `Marta Ruiz,marta.ruiz@example.invalid,`. No hay ningún aviso de que faltaba la columna.
- Archivo, función o pantalla que explica la diferencia: `importar.py:52`, en `importar()`, hace `(registro.get(c) or "").strip()`, así que la columna ausente se convierte en `""`. `importar.py:13` solo exige `nombre` y `email`. `importar.py:69-72` escribe siempre con `fieldnames=CAMPOS`. El valor por defecto es «vacío», no un valor inventado como el `"urgente"` de la imprenta.
- Qué dijo el agente y qué pudiste verificar: predijo `ACEPTADO`, la cabecera de tres columnas, la fila con el teléfono vacío y la falta de aviso. Citó `importar.py:13,52,53,69-72`. Las citas coinciden y todo se confirmó al ejecutar. No hubo afirmaciones falsas.
- Decisión pendiente y persona que puede confirmarla: quien sea responsable del alta de contactos debe decidir si un lote sin la columna `telefono` se acepta en silencio (situación actual), se acepta con aviso o se rechaza por formato de cabecera. Por ahora el valor por defecto vacío queda como está.
- Tiempo y correcciones: manual de 15:42:29 a 15:42:30 (menos de 1 min, más la preparación de los lotes). Asistido: el agente compartido con los perfiles 02, 03, 04 y 06 tardó unos 37 s, más 1 min de contraste. Correcciones: 0.
