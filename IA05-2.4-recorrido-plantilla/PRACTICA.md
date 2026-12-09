# IA05 · 2.4 · Refactorizar y verificar el README

Descomprime el ZIP en una carpeta nueva, abre ahí la terminal y comprueba `python --version` (en Windows también vale `py -3 --version`). Solo necesitas Python 3. Las referencias son ficticias.

1. Ejecuta `python -m unittest -v`. Los tres casos deben pasar. Las salidas son WEB-AB-12 y ALM-AB-12, y un código vacío provoca un error.
2. Pide a un asistente un plan en dos pasos para eliminar el duplicado. Extrae una función que recorte, ponga en mayúsculas y valide. Pasa primero una de las funciones a usarla. Ejecuta la misma suite. Después pasa la otra y repite. Revisa el diff y conserva las funciones públicas.
3. Ejecuta el ejemplo del README tal como está. Identifica el error y actualízalo con los comandos reales. Documenta canales, código de entrada, salida y errores.
4. Comprueba `python pedidos.py web " ab-12 "`, `python pedidos.py almacen " ab-12 "` y el comando de pruebas. Los dos prefijos deben mantenerse.
5. Variación: prueba la referencia ` cd-34 ` por los dos canales. Prepara una solicitud breve explicando alcance, evidencia y cómo revertir. Para una migración más amplia, describe un criterio y un paso de vuelta atrás por fase.
