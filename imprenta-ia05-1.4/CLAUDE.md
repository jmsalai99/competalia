# Instrucciones para trabajar en este proyecto

## Precaución: plazo y recargo

- `presupuesto.py:2` convierte un plazo ausente en `"urgente"` y cobra 20 EUR de recargo (`presupuesto.py:5`). Está pendiente decidir si es intencionado; ver `MAPA_PROYECTO.md`.
- No modifiques `app.py`, `presupuesto.py` ni `lote.py` hasta que esa decisión esté tomada.
- `calcular` devuelve céntimos y la usan `app.py:9` y `lote.py:5`. Un cambio en ella afecta a los dos.
- Antes y después de cualquier cambio, ejecuta `python -m unittest -v`. Si cambias la conducta del plazo, actualiza `test_presupuesto.py` en el mismo cambio.
- Comprueba que el programa sigue intacto con `git diff HEAD -- app.py presupuesto.py lote.py`.
