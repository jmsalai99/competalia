# IA05 3.1 · Cola de revisión cuando falla el proveedor

Usa Python 3.11 o posterior. Para el paso normal necesitas una sesión autorizada de Claude Code. Los otros dos pasos funcionan sin cuenta.

1. Ejecuta python alternativa.py normal. La consulta habitual se clasifica como pedido.
2. Ejecuta python alternativa.py caida. Un puerto de prueba local sin servidor provoca un fallo controlado sin desconectar tu equipo.
3. Ejecuta python alternativa.py cola desde otra ejecución. Se conserva un solo pendiente aunque se haya enviado dos veces el mismo ID. El pedido queda en revisión y no se tramita.
4. Para repetir desde cero usa --cola con un nombre de base nuevo. Usa datos ficticios.

| Entrada e ID | Error observado | Qué se conserva | Alternativa y responsable | Reintento sin duplicación |
| --- | --- | --- | --- | --- |
| | | | | |
