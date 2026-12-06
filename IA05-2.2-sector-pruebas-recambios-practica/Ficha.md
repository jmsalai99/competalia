# IA05 2.2 · Añade una prueba de límite de tu sector

Extrae el ZIP y usa Python 3.
1. Ejecuta python sector.py contrato. La tienda solo admite coincidencias de referencia completas, con tolerancia a espacios exteriores.
2. Ejecuta python sector.py mutacion. La variante que compara por prefijo admite referencias distintas. Verás código de salida 2, que aquí confirma que la prueba detecta el cambio.
3. Ejecuta python sector.py estable. Las mismas pruebas pasan con la coincidencia exacta. La entrada CR-12 debe distinguirse de CR-123 y CR-012.
4. Elige el caso equivalente de tu puesto. Antes de cambiar el código, acota lo que quieres proteger y qué resultado tiene respaldo.


## Llévalo a tu puesto

| Perfil | Punto que puedes sustituir |
| --- | --- |
| Backend | Una clave repetida y la política de escritura |
| Frontend | Un campo vacío y el estado del formulario |
| QA | Dos entradas casi idénticas con resultados distintos |
| DevOps | La condición que bloquea un cambio de configuración |
| Ingeniería de datos | Una referencia mal formada y el motivo de rechazo |
| Soporte | Una operación no reproducible y la información que falta |

| Mi caso | Fuente o versión | Entrada habitual y límite | Salida observada | Decisión y responsable |
| --- | --- | --- | --- | --- |
| QA: dos referencias casi idénticas con resultados distintos (`FR-208` existe, `FR-2080` no; referencias inventadas) | Contrato de recambios v1: coincidencia exacta tras quitar espacios exteriores (commit `75833c8`) | Habitual: `FR-208` y `" FR-208 "` deben encontrarse. Límite: `FR-2080` debe rechazarse, porque solo se diferencia en un carácter añadido al final | `python sector.py estable` (comparación exacta): 0/7 fallos, código 0. `python sector.py mutacion` (comparación por prefijo): 2/7 fallos, código 2, porque acepta `CR-123` y `FR-2080` | No se fusiona si alguna de las dos comprobaciones falla. Responsable: quien revisa la PR (QA) |
