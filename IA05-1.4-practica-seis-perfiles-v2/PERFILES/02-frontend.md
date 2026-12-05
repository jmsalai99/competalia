# Frontend · Formulario con un valor vacío

## Comprueba primero la imprenta

Los dos comandos de app.py muestran qué respuesta recibe la interfaz con y sin plazo. El ZIP de la imprenta se ejecuta en terminal.

## Repítelo en tu trabajo

En un formulario de prueba, rellena los mismos datos dos veces y deja vacío solo el campo elegido. Comprueba el mensaje, si se conserva el resto del formulario y si se envía la solicitud.

Guarda esta evidencia. Captura del estado visible sin datos reales y componente que muestra el error.

- Imprenta (comprobado): la «interfaz» es la terminal. Con plazo recibe `Presupuesto: 50.00 EUR` y sin plazo `Presupuesto: 70.00 EUR`. En ningún caso hay mensaje de error ni aviso de recargo. Un valor vacío explícito (`--plazo ""`) sí lo rechaza argparse: `invalid choice: ''` con código 2.
- Proyecto o flujo: tu proyecto no tiene interfaz web. Se creó un formulario de prueba estático (`copias-de-prueba/formulario/index.html`) con los mismos campos que el importador: `nombre` y `email` con `required` (equivale a `importar.py:13`) y `telefono` opcional. Se sirvió en local (`python -m http.server`, 127.0.0.1:8765) y se probó con Playwright. Lo que se observa es la validación nativa del navegador, no lógica escrita a propósito.
- Entrada normal y salida observada: `Marta Ruiz` / `marta.ruiz@example.invalid` / `600000010` → el formulario se envía y llega `enviado.html?nombre=Marta+Ruiz&email=marta.ruiz%40example.invalid&telefono=600000010`.
- Entrada límite y salida observada: mismos datos y email vacío → no se envía (la URL sigue en `index.html`). El navegador muestra «Completa este campo» en el email y le da el foco. Nombre y teléfono se conservan. La captura sin datos reales está en `copias-de-prueba/formulario/email-vacio.png`. Variantes:
  - email con solo espacios: el navegador lo recorta a `""` y tampoco se envía;
  - email `abc`: no se envía, con el mensaje «Incluye un signo "@"…»;
  - **nombre con solo espacios: sí se envía** (`nombre=+++`).
- Archivo, función o pantalla que explica la diferencia: el componente que muestra el error es la validación nativa (`required`, `type="email"`) de `index.html:7-8`. `required` no recorta espacios en un campo de texto, pero `importar.py:52-53` sí lo hace. Con la misma fila, el importador da `RECHAZADO fila 2: falta nombre`. Al revés, el email `abc` que bloquea el navegador el importador lo da por `ACEPTADO`, porque no valida el formato.
- Qué dijo el agente y qué pudiste verificar: predijo las cuatro conductas (vacío y espacios en el email bloquean, nombre con espacios se envía, `abc` lo bloquea el navegador y lo acepta el importador), citando `index.html:6-8` e `importar.py:52-53`. Todas se confirmaron en el navegador y en la terminal. No hubo afirmaciones falsas.
- Decisión pendiente y persona que puede confirmarla: quien sea responsable del alta de contactos debe decidir si el formulario y el importador deben aplicar la misma regla, es decir, recortar espacios en el nombre y validar el formato del email en los dos sitios. Hoy un nombre de solo espacios pasa el formulario y lo rechaza el importador, y un email sin `@` pasa el importador.
- Tiempo y correcciones: manual de 15:43:19 a 15:44:05 (≈1 min). Asistido: el agente compartido (unos 37 s) más el contraste. Correcciones: 1 de procedimiento. La primera captura falló porque Playwright solo escribe dentro del espacio de trabajo, así que se guardó allí y se movió a `copias-de-prueba/formulario/`. El resultado no cambió.
