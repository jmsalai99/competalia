# IA05 3.1 · Clasificar con un servicio HTTP local

Usa Python 3.11 o posterior, Claude Code con una sesión autorizada y datos ficticios. El servidor escucha en 127.0.0.1. No requiere dependencias externas de Python.

1. Ejecuta python cierre.py consulta. Envía un POST válido a la API local y compara con una entrada vacía.
2. Ejecuta python cierre.py medir para repetir las veinte consultas autorizadas. Consume cuota de tu plan.
3. Ejecuta python cierre.py informe para ver las mediciones del rodaje sin una cuenta. Compara aciertos, tokens nuevos informados, tokens de caché y el modelo devuelto.
4. Si necesitas un coste facturado, consulta el panel de tu cuenta. Con esta ruta no tienes un precio verificado por petición. Usa los campos separados de caché si comparas mediciones.

| Modelo | Aciertos | Tokens nuevos / caché | Coste comprobado | Revisión pendiente |
| --- | --- | --- | --- | --- |
| claude-sonnet-5-5 | 20/20 | Nuevos: 40 de entrada y 1260 de salida / Caché: 53 261 de lectura y 26 575 de escritura | No comprobado: esta ruta no informa del precio por petición | 4 casos derivados a revisión (C04, C12, C13 y C20); consultar el coste en el panel de la cuenta |
