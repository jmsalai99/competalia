# IA05 1.4 · Prueba manual y asistida

Usa un proyecto conocido o parte del ZIP de la imprenta. Decide primero qué
conducta vas a observar. Trabaja sobre una copia y con datos ficticios.

| Campo | Ejemplo | Tu caso |
|---|---|---|
| Entrada normal | 100 copias, plazo normal | `python app.py 100 --plazo normal` y fila `A-01: (100, "normal")` de `lote.py` |
| Caso límite | 100 copias, plazo ausente | `python app.py 100` (sin `--plazo`) y fila `A-02: (100, None)` de `lote.py` |
| Resultado observado | 50,00 € normal, 70,00 € sin plazo | `Presupuesto: 50.00 EUR` / `Presupuesto: 70.00 EUR`. `lote.py`: `A-01: 50.00 EUR`, `A-02: 70.00 EUR`. Las tres salen con código 0. Control: `--plazo urgente` también da `70.00 EUR`. Python 3.15.2, 05/12/2026 |
| Fuente | app.py y lote.py llaman a presupuesto.calcular | `app.py:9` y `lote.py:5` llaman a `calcular`. La decisión está en `presupuesto.py:2` (`plazo = plazo or "urgente"`). El recargo de 2000 céntimos está en `presupuesto.py:4-5` |
| Afirmación comprobada | El plazo ausente se trata como urgente | Confirmada: sin plazo se cobra igual que urgente (70,00 €) y no como normal (50,00 €). Sin `--plazo`, argparse entrega `None` (comprobado aparte). `--plazo ""` no llega al cálculo: argparse lo rechaza con código 2 |
| Decisión pendiente | Confirmar con negocio si debe seguir así | Que negocio diga si, cuando falta el plazo, se cobra urgente, se cobra normal o se rechaza el pedido. Ahora no se avisa al cliente de que se ha aplicado el recargo |

Prueba primero a mano y registra cómo la repetirías. Después pide al agente
el mapa con referencias y contrasta sus afirmaciones con la ejecución.

| Método | Minutos hasta aceptar el resultado | Correcciones necesarias | Evidencia |
|---|---|---|---|
| Manual | ≈1 (15:34:27–15:34:28, más la lectura de los tres archivos) | 0 | Salidas de los tres comandos (arriba) y lectura de `presupuesto.py:2-6`. Para repetirlo: desde la carpeta extraída, `python app.py 100 --plazo normal`, `python app.py 100`, `python lote.py`, y comparar con 50.00 / 70.00 / A-01 50.00 y A-02 70.00 |
| Asistido | ≈1 (unos 20 s del agente y 1 min de contraste, hasta las 15:35:00) | 0 | Agente de solo lectura con `ENCARGO-SECTOR.txt`. Sus 12 referencias distintas coinciden con el código (`app.py:6,7,9,10`, `lote.py:3,5,6` y `presupuesto.py:1,2,3,4-5,6`). Sus deducciones se confirmaron ejecutando: sin `--plazo` llega `None` y da 70.00, `--plazo urgente` da 70.00 y `--plazo normal` da 50.00. Única deducción sin comprobar: que `str \| None` falle en Python < 3.10, porque solo hay 3.15 instalado |

Nota: los tiempos son los de esta sesión, en la que Claude hizo las dos pasadas. No son tus tiempos a mano. Si quieres compararlos con los tuyos, cronométrate repitiendo los pasos manuales.

## Variante por perfil

| Perfil | Conducta que se puede comprobar | Resultado observado (05/12/2026, copias de prueba, datos ficticios) | Minutos (manual / asistido) | Correcciones |
|---|---|---|---|---|
| [Backend](PERFILES/01-backend.md) | Una solicitud con un campo opcional ausente | Un lote sin la columna `telefono` se acepta en silencio y se guarda con el teléfono vacío (`importar.py:52`) | <1 / ≈1 | 0 |
| [Frontend](PERFILES/02-frontend.md) | Un formulario vacío o en estado de error | Con el email vacío el formulario no se envía («Completa este campo») y conserva el resto. Un nombre de solo espacios sí se envía, aunque el importador lo rechaza | ≈1 / ≈1 | 1 (ruta de la captura, sin efecto en el resultado) |
| [QA y testing](PERFILES/03-qa.md) | Una entrada justo en el límite de una regla | 4 pruebas de caracterización (2 de la imprenta y 2 del importador) pasan: `OK` | <1 / ≈1 | 0 |
| [DevOps e infraestructura](PERFILES/04-devops.md) | Una configuración opcional ausente en un entorno local | Sin `--base` y desde otra carpeta: arranca, `Base: 0 -> 1`, y crea un `contactos.csv` nuevo sin tocar la base real (`importar.py:82`) | <1 / ≈1 | 0 |
| [Ingeniería de datos](PERFILES/05-datos.md) | Una fila con un dato obligatorio ausente | La fila sin email se rechaza y el resto del lote entra (`Base: 2 -> 3`). No hay revisión. Con líneas en blanco, el número de fila no coincide con la línea | ≈1 / ≈1 | 0 |
| [Soporte de segundo nivel](PERFILES/06-soporte.md) | Un caso del usuario que se pueda reproducir con datos ficticios | Se reproduce `DUPLICADO` con `JOSE.NUNEZ@…`: la base ya tiene la versión en minúsculas y el mensaje no dice cuál es | <1 / ≈1 | 0 |

Los tiempos son los de Claude en esta sesión: desde la primera ejecución hasta aceptar el resultado, sin contar la redacción de comandos y pruebas. En la parte asistida, un mismo agente de solo lectura respondió a los perfiles 01, 02, 03, 04 y 06 en unos 37 s, y otro al 05 en unos 21 s. Se contrastaron todas sus citas archivo:línea y ninguna afirmación resultó falsa. Las copias, los lotes y las pruebas están en [copias-de-prueba/](copias-de-prueba/LEEME.md).

Consulta a quien tenga responsabilidad sobre la regla antes de modificarla.
