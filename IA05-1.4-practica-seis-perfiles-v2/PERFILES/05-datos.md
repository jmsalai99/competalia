# Ingeniería de datos · Fila incompleta en un lote

## Comprueba primero la imprenta

Ejecuta python lote.py. La fila A-01 sale por 50 euros y A-02, sin plazo, por 70 euros. Ambas pasan por la misma función.

## Repítelo en tu trabajo

Usa dos filas ficticias: una completa y otra sin un campo obligatorio. Observa si la segunda se contabiliza, se rechaza o se envía a revisión.

Guarda esta evidencia. Identificador ficticio de cada fila, total de filas procesadas y regla que explica el resultado.

- Proyecto o flujo: importación de contactos por lotes CSV, `imprenta-ia05-1.4/importacion_contactos/importar.py`. Se ejecutó en una copia de pruebas, guardada en `copias-de-prueba/importacion_contactos/`, con datos ficticios del dominio `example.invalid`. La base de partida tenía 2 contactos (huella `4603e09a0474`). Para los casos sueltos se usó una base desechable (`--base base_prueba.csv`). Python 3.15.2, 05/12/2026.
- Entrada normal y salida observada: la fila 2 es `Marta Ruiz,marta.ruiz@example.invalid,600000010` → `ACEPTADO fila 2: Marta Ruiz`. Sí se contabiliza.
- Entrada límite y salida observada: lote `fila_incompleta.csv` con la fila 2 de antes y la fila 3 `Pablo Sanz,,600000011` (email vacío).
  `python importar.py fila_incompleta.csv` → `ACEPTADO fila 2: Marta Ruiz` / `RECHAZADO fila 3: falta email` / `Base: 2 -> 3 contactos`, código 0.
  Se procesan 2 filas: 1 entra y 1 se rechaza. Ninguna va a revisión. Variantes, todas con `RECHAZADO … falta email`: email solo con espacios (`Pablo Sanz,   ,600000011`) y fila corta (`Elena Vidal`). Una fila corta a la que solo le falta el teléfono (`Raúl Mora,raul.mora@example.invalid`) entra con el teléfono vacío.
- Archivo, función o pantalla que explica la diferencia: `importar.py:52` normaliza con `(registro.get(c) or "").strip()`, así que vacío, solo espacios y columna ausente quedan como `""`. `importar.py:13` declara obligatorios `nombre` y `email`. `importar.py:53-56` rechaza la fila y sigue con el lote. Es lo contrario de la imprenta: allí `presupuesto.py:2` (`plazo or "urgente"`) convierte el valor ausente en el caso más caro sin avisar. Aquí el ausente se informa y no entra.
- Qué dijo el agente y qué pudiste verificar: se le pidió un mapa de solo lectura con citas. Sus 21 referencias archivo:línea distintas coinciden con el código. Todas sus deducciones se confirmaron al ejecutar: vacío, espacios y fila corta sin email dan `RECHAZADO`, una fila sin teléfono se acepta, el recuento pasa de N a N+1 y no existe el estado «revisión». También avisó de que la numeración cuenta registros y no líneas físicas. Se comprobó con `fila_con_blanco.csv`: Pablo está en la línea física 4 y el informe dice `fila 3`. Ninguna afirmación del agente resultó falsa. Correcciones necesarias: 0.
- Decisión pendiente y persona que puede confirmarla: quien sea responsable de los datos de contactos debe decidir dos cosas. Primera, si una fila sin email debe seguir rechazándose o ir a una cola de revisión (hoy solo queda en la salida de la terminal). Segunda, si el informe debe dar la línea física del CSV en vez del número de registro, para localizar la fila cuando hay líneas en blanco. Hasta que lo decida, no se modifica la regla.
- Tiempo y correcciones: manual de 15:34:51 a 15:34:52 para el lote incompleto, y hasta las 15:35:43 con las variantes que deducía el agente (≈1 min). Asistido: agente propio de unos 21 s, más 1 min de contraste. Correcciones: 0.
