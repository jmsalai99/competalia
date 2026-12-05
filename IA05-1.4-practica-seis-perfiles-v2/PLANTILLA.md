# IA05 1.4 · Prueba manual y asistida

Usa un proyecto conocido o parte del ZIP de la imprenta. Decide primero qué
conducta vas a observar. Trabaja sobre una copia y con datos ficticios.

| Campo | Ejemplo | Tu caso |
|---|---|---|
| Entrada normal | 100 copias, plazo normal | |
| Caso límite | 100 copias, plazo ausente | |
| Resultado observado | 50,00 € normal, 70,00 € sin plazo | |
| Fuente | app.py y lote.py llaman a presupuesto.calcular | |
| Afirmación comprobada | El plazo ausente se trata como urgente | |
| Decisión pendiente | Confirmar con negocio si debe seguir así | |

Prueba primero a mano y registra cómo la repetirías. Después pide al agente
el mapa con referencias y contrasta sus afirmaciones con la ejecución.

| Método | Minutos hasta aceptar el resultado | Correcciones necesarias | Evidencia |
|---|---|---|---|
| Manual | | | |
| Asistido | | | |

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
