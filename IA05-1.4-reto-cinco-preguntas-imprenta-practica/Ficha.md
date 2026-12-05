# Ficha editable · IA05 1.4 · Cinco preguntas al entrar en un proyecto

Extrae el ZIP y abre una terminal aquí. Necesitas Python 3.10 o posterior. Los datos son ficticios.

1. Ejecuta python reto.py mapa para ver qué archivos cubren la ejecución, el cálculo y el lote.
2. Abre Solicitud.txt. Si tienes acceso autorizado a Claude Code, ejecuta python reto.py revisar para pedir las cinco preguntas. La consulta es de solo lectura. Puedes redactarlas tú.
3. Ejecuta python reto.py comprobar. Comprueba los importes de 50 y 70 EUR y el cálculo compartido. Contrasta cada respuesta con el archivo o comando correspondiente.
4. Abre Cinco-preguntas.md y traslada las respuestas que puedas demostrar a la documentación del proyecto. Deja una pregunta abierta para el responsable del negocio.

| Pregunta | Respuesta | Archivo, línea o comando | Pendiente y responsable |
| --- | --- | --- | --- |
| 1. ¿Cómo arranco el programa? | Con Python 3.10 o posterior, indicando el número de copias: `python app.py 100`. | `app.py:5-10`; comando `python app.py 100` | — |
| 2. ¿Cómo indico un plazo normal? | Con la opción `--plazo normal`. Para 100 copias da 50.00 EUR (50 céntimos por copia, sin recargo). | `app.py:7`, `presupuesto.py:3`; comando `python app.py 100 --plazo normal` → 50.00 EUR | — |
| 3. ¿Qué pasa si omito el plazo? | Se cobra como urgente. Para 100 copias da 70.00 EUR. | `presupuesto.py:2` (`plazo = plazo or "urgente"`); comando `python app.py 100` → 70.00 EUR | Abierta: ¿se quiere mantener el recargo cuando no se indica plazo? Responsable del negocio |
| 4. ¿Dónde se añade el recargo? | En la función `calcular`, que suma 2000 céntimos (20 EUR) si el plazo es urgente. | `presupuesto.py:4-5` | — |
| 5. ¿Usa el lote la misma regla? | Sí: importa y llama a la misma función `calcular`. A-01 (normal) da 50.00 EUR y A-02 (sin plazo) da 70.00 EUR. | `lote.py:1`, `lote.py:5`; comando `python lote.py` | — |

Pide a alguien que abra el proyecto con solo tus respuestas. Registra qué tuvo que preguntar. Repite con otro programa pequeño de tu trabajo.
