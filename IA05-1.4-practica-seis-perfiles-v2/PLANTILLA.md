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
| Asistido | ≈1 (unos 20 s del agente y 1 min de contraste, hasta las 15:35:00) | 0 | Agente de solo lectura con `ENCARGO-SECTOR.txt`. Las 14 citas coinciden con el código (`app.py:6,7,9,10`, `lote.py:3,5,6`, `presupuesto.py:1-6`). Sus deducciones se confirmaron ejecutando: sin `--plazo` llega `None` y da 70.00, `--plazo urgente` da 70.00 y `--plazo normal` da 50.00. Única deducción sin comprobar: que `str \| None` falle en Python < 3.10, porque solo hay 3.15 instalado |

Nota: los tiempos son los de esta sesión, en la que Claude hizo las dos pasadas. No son tus tiempos a mano. Si quieres compararlos con los tuyos, cronométrate repitiendo los pasos manuales.

## Variante por perfil

| Perfil | Conducta que se puede comprobar |
|---|---|
| Backend | Una solicitud con un campo opcional ausente |
| Frontend | Un formulario vacío o en estado de error |
| QA y testing | Una entrada justo en el límite de una regla |
| DevOps e infraestructura | Una configuración opcional ausente en un entorno local |
| Ingeniería de datos | Una fila con un dato obligatorio ausente |
| Soporte de segundo nivel | Un caso del usuario que se pueda reproducir con datos ficticios |

Consulta a quien tenga responsabilidad sobre la regla antes de modificarla.
