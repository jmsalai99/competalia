# Competalia · IA05 · Prácticas

Prácticas del módulo IA05 (lecciones 1.3, 1.4, 2.1, 2.2, 2.4, 3.1 y 3.2). Cada carpeta es un proyecto independiente. Las que tienen `README.md` explican ahí qué hay que hacer y enlazan el resto de su documentación. Las que no lo tienen se enlazan directamente a su archivo de inicio. Todos los datos son ficticios.

## Lección 1.3

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Ramas y pull requests](IA05-1.3-ramas-y-pull-requests-practica/README.md) | Corregir la incidencia INC-013 (descuentos de más del 100 %) en una rama, con agentes de permisos limitados, revisión y fusión | [LEEME.md](IA05-1.3-ramas-y-pull-requests-practica/LEEME.md) |
| [Sección 6 · Trazabilidad y plantillas](IA05-1.3-seccion-6-trazabilidad-y-plantillas/README.md) | Normalizar un CSV de pedidos a unidades, conservando el origen de cada dato y separando lo aceptado de lo pendiente de revisión | [LEEME.md](IA05-1.3-seccion-6-trazabilidad-y-plantillas/LEEME.md) |
| [Una tarea de tu sector por una rama](IA05-1.3-sector-rama-con-fuentes-practica/README.md) | Demostración de una tarea delegada en una rama: una fuente versionada, un único archivo autorizado y una prueba antes y después | [Ficha.md](IA05-1.3-sector-rama-con-fuentes-practica/Ficha.md) |

## Lección 1.4 · Programa de presupuestos de la imprenta

Las cuatro prácticas usan el mismo programa: 100 copias cuestan 50 EUR con plazo normal y 70 EUR si no se indica plazo. Queda pendiente que el responsable del negocio decida si un pedido sin plazo debe pagar el recargo de urgencia.

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Imprenta IA05 1.4](imprenta-ia05-1.4/README.md) | La práctica principal: mapa del proyecto, pruebas de caracterización y el importador de contactos | [MAPA_PROYECTO.md](imprenta-ia05-1.4/MAPA_PROYECTO.md) |
| [Una práctica para seis perfiles](IA05-1.4-practica-seis-perfiles-v2/README.md) | Repetir el método en seis perfiles: backend, frontend, QA, DevOps, datos y soporte | [00-EMPIEZA-AQUI.md](IA05-1.4-practica-seis-perfiles-v2/00-EMPIEZA-AQUI.md) |
| [Reto · Cinco preguntas](IA05-1.4-reto-cinco-preguntas-imprenta-practica/README.md) | Las cinco preguntas que haría una persona recién incorporada, respondidas con pruebas | [Ficha.md](IA05-1.4-reto-cinco-preguntas-imprenta-practica/Ficha.md) |
| [Línea base y comparación](IA05-1.4-linea-base-y-comparacion-plantilla/EMPIEZA-AQUI.md) | Fijar la línea base: sin plazo, `base` cobra 70 EUR y la candidata 50 EUR. Comparar intentos manuales y asistidos en una hoja de Excel y revisar el caso de importación de contactos | [EMPIEZA-AQUI.md](IA05-1.4-linea-base-y-comparacion-plantilla/EMPIEZA-AQUI.md) |

## Lección 2.1

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Revisión de tres propuestas](IA05-2.1-final-revision-tres-pr-practica-v2/README.md) | Aplicar una lista de revisión a tres PR ficticias con un agente de solo lectura, comprobar cada comentario y repetir el método con tres cambios del repositorio | [Ficha.md](IA05-2.1-final-revision-tres-pr-practica-v2/Ficha.md) |
| [El punto crítico de tu sector](IA05-2.1-sector-revisar-catering-practica/README.md) | Un pedido de catering sin comensales se guardaba como 0 en lugar de conservar 12: reproducir el fallo con la entrada vacía, llevarlo a la lista de revisión citando la fuente y corregir el borrador | [Ficha.md](IA05-2.1-sector-revisar-catering-practica/Ficha.md) |
| [Reto · Cinco errores sutiles](IA05-2.1-reto-cinco-errores-sutiles-practica/README.md) | Afinar una lista de revisión de Python con una calculadora de pedidos cuya propuesta baja el umbral de descuento de 10 a 5 unidades, y quedarse solo con las observaciones verificables | [Ficha.md](IA05-2.1-reto-cinco-errores-sutiles-practica/Ficha.md) |
| [Sección 6 · Descuentos y evidencia](IA05-2.1-seccion-6-descuentos-y-evidencia/LEEME.md) | Decidir si una propuesta de descuento está lista: contrastar el umbral (desde 10 unidades inclusive) y el pedido A (80,00 € frente a los 72,00 € de la propuesta) con las fuentes, y dejar pendiente cuándo se redondea. Incluye segunda lectura, indicador y cierre | [LEEME.md](IA05-2.1-seccion-6-descuentos-y-evidencia/LEEME.md) |

## Lección 2.2 · Pruebas primero

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Pruebas que detectan cambios reales](IA05-2.2-recorrido-plantilla/PRACTICA.md) | Con una sola prueba (12 unidades), cambiar `>=` por `>` en el descuento no se detecta. Hay que añadir los casos de 9, 10 y -1 a partir de la especificación y comprobar el programa real con `comprobar_flujo.py` | [EMPIEZA-AQUI.md](IA05-2.2-recorrido-plantilla/EMPIEZA-AQUI.md) |
| [Una prueba de límite de tu sector](IA05-2.2-sector-pruebas-recambios-practica/Ficha.md) | Recambios: la referencia tiene que coincidir completa, admitiendo espacios en los extremos. `CR-12` no puede aceptar `CR-123` ni `CR-012`, y la prueba detecta la variante que compara por prefijo | [Ficha.md](IA05-2.2-sector-pruebas-recambios-practica/Ficha.md) |
| [Reto · Diez casos límite](IA05-2.2-reto-diez-casos-limite-practica/Ficha.md) | De diez ideas a pruebas con contrato: añadir solo los casos que la especificación respalda (9, 10, 11, 12 y -1) y pedir aclaración del resto (pedido vacío, decimales, precio vacío, máximo) | [Ficha.md](IA05-2.2-reto-diez-casos-limite-practica/Ficha.md) |
| [Cambio con pruebas primero](IA05-2.2-final-pruebas-primero-practica/Ficha.md) | Normalizar referencias con las pruebas congeladas: dos casos fallan antes, un agente en solo lectura propone el cambio y la misma suite pasa después, con el hash de las pruebas sin cambios | [Ficha.md](IA05-2.2-final-pruebas-primero-practica/Ficha.md) |
| [Sección 6 · Clasificar casos de prueba](IA05-2.2-seccion-6-practica/00-Abrir-seccion-6.md) | Clasificar seis casos de un descuento del 10 % desde 10 unidades inclusive como Prueba, Sin aviso o Pendiente con `Guia.tsv`, y evaluar una regla piloto que usa «mayor que diez»: deja sin aviso el umbral exacto (B), avisa de más en un pedido habitual (C) y deja dos pendientes (redondeo y orden de descuentos). `comprobar_descuento.py` calcula los importes. Incluye segunda lectura, indicador y seis incidencias propias | [Empieza-aqui.md](IA05-2.2-seccion-6-practica/Empieza-aqui.md) |

## Lección 2.4 · Refactorizar y documentar

Las seis primeras prácticas usan dos programas pequeños que generan etiquetas para dos canales y repiten la misma limpieza de la referencia. El refactor la unifica sin cambiar los prefijos. El reto final no incluye esos programas: parte de un historial de veinte commits ficticios y lo convierte en notas de versión para usuarios.

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Refactorizar y verificar el README](IA05-2.4-recorrido-plantilla/PRACTICA.md) | Eliminar el duplicado en dos pasos, con las mismas tres pruebas después de cada uno, y corregir un `README.md` cuyo comando falla a propósito | [EMPIEZA-AQUI.md](IA05-2.4-recorrido-plantilla/EMPIEZA-AQUI.md) |
| [Refactor de referencias](IA05-2.4-sector-refactor-referencias-practica/README.md) | Extraer la normalización de los canales tienda y almacén, comparar las salidas antes y después (`TD-CR-12` y `AL-CR-12`) y registrar dudas y pendientes | [Ficha.md](IA05-2.4-sector-refactor-referencias-practica/Ficha.md) |
| [Refactor y descripción de la PR](IA05-2.4-refactor-y-descripcion-PR-plantilla/EMPIEZA-AQUI-PR.md) | El mismo refactor de referencias, con una plantilla y un ejemplo para redactar una solicitud de cambios revisable | [EMPIEZA-AQUI-PR.md](IA05-2.4-refactor-y-descripcion-PR-plantilla/EMPIEZA-AQUI-PR.md) |
| [Ampliación · Entrega reproducible](IA05-2.4-ampliacion-entrega-reproducible-practica/README.md) | Corregir un borrador de README cuyo comando sale con código 2 y comprobar que otra persona puede generar `WEB-AB-12` y `ALM-AB-12` solo con las instrucciones | [Ficha.md](IA05-2.4-ampliacion-entrega-reproducible-practica/Ficha.md) |
| [Cierre con informe de deuda](IA05-2.4-final-informe-deuda-practica/README.md) | Cerrar el refactor de etiquetas con `cierre.py`: ver el cambio, repetir las pruebas en el original y la copia, y dejar pendiente el formato de un tercer canal hasta tener ejemplos | [Ficha.md](IA05-2.4-final-informe-deuda-practica/Ficha.md) |
| [Segunda lectura y entrega](IA05-2.4-segunda-lectura-y-entrega-plantilla/README.md) | Comprobar como destinatario que el README se sigue sin preguntar nada (tres comandos de tres) y que el resumen para relevo conserva las reglas, incluido el rechazo del código vacío. Repite el método con el procedimiento para añadir un proyecto a este repositorio | [EMPIEZA-AQUI.md](IA05-2.4-segunda-lectura-y-entrega-plantilla/EMPIEZA-AQUI.md) |
| [Reto · Notas de versión](IA05-2.4-reto-notas-de-version-practica/README.md) | Convertir veinte commits ficticios en dos notas públicas vinculadas a su SHA, con un agente de solo lectura y una segunda lectura, separando los cambios internos y los que el historial no sustenta | [Ficha.md](IA05-2.4-reto-notas-de-version-practica/Ficha.md) |

## Lección 3.1 · Validar respuestas y estimar el coste

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Valida una respuesta y proyecta el coste](IA05-3.1-pruebalo-desde-cero-plantilla-v2/README.md) | Rechazar una clasificación de soporte con una categoría desconocida (`urgente`), comprobar las respuestas de tres modelos frente a una referencia (10/10) y proyectar el coste de mil llamadas a partir de los tokens y las tarifas (2,00 USD con los datos de ejemplo) | [EMPIEZA-AQUI.md](IA05-3.1-pruebalo-desde-cero-plantilla-v2/EMPIEZA-AQUI.md) |
| [Compara modelos y protege tu presupuesto](IA05-3.1-Claude-GPT-Gemini-plantilla-v2/EMPIEZA-AQUI.md) | Clasificar diez mensajes de soporte con Claude, GPT y Gemini, comprobar cada respuesta con `comprobar.py` (10/10 en las tres) y ver con `limite_local.py` cómo una cuota local bloquea la segunda petición antes de enviarla | [EMPIEZA-AQUI.md](IA05-3.1-Claude-GPT-Gemini-plantilla-v2/EMPIEZA-AQUI.md) |
| [Controles de gasto](IA05-3.1-controles-gasto-plantilla/EMPIEZA-AQUI.md) | Los mismos mensajes y la misma cuota local, con una ficha para registrar el importe mensual, la alerta y el tope del proveedor. Sin API conectada, esos ajustes quedan como «Consola pendiente» | [FICHA-CONTROL-DE-GASTO.md](IA05-3.1-controles-gasto-plantilla/FICHA-CONTROL-DE-GASTO.md) |
| [Servicio de tu sector con una excepción](IA05-3.1-sector-prototipo-con-excepcion-practica/Ficha.md) | Consultar el estado de un pedido ficticio citando la fuente. Si dos fuentes se contradicen («En tránsito» y «Entregado»), el programa se detiene sin llamar al modelo y deriva a soporte | [Ficha.md](IA05-3.1-sector-prototipo-con-excepcion-practica/Ficha.md) |
| [Clasificar con un servicio HTTP local](IA05-3.1-final-microservicio-medido-practica/README.md) | Clasificar mensajes ficticios (pedido, factura, incidencia o revisión) con `cierre.py`: un POST válido devuelve 200 y uno vacío 400 sin llamar al proveedor. Medir veinte casos (20/20 aciertos), con los tokens nuevos y los de caché por separado y el coste facturado sin comprobar | [Ficha.md](IA05-3.1-final-microservicio-medido-practica/Ficha.md) |

## Lección 3.2 · Responder con documentos y comprobar la cita

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Responde con documentos y comprueba la cita](IA05-3.2-comprueba-la-cita-plantilla-v2/README.md) | Responder a preguntas de soporte solo con los pasajes recuperados de manuales ficticios. Corregir una búsqueda que confunde el BR-4 con el BR-40, comprobar con `rag.py` que cada respuesta cita su pasaje exacto y que responde «No consta» si no hay una fuente autorizada (5/5 y 5/5), y repetirlo con dos preguntas nuevas (6/6 y 6/6) | [EMPIEZA-AQUI.md](IA05-3.2-comprueba-la-cita-plantilla-v2/EMPIEZA-AQUI.md) |

## Requisitos

- Python 3. Las prácticas de la imprenta necesitan Python 3.10 o posterior. En la lección 3.1, el servicio de tu sector y el servicio HTTP local necesitan Python 3.11 o posterior, igual que la práctica de la lección 3.2.
- Git.
- Para los pasos con agente, acceso autorizado a Claude Code. Siempre es opcional.
- Para medir una llamada real en la lección 3.1, un proyecto de API autorizado. También es opcional.

## Contribuir

Trabaja en una rama y abre una pull request contra `main`. La [plantilla de pull request](.github/pull_request_template.md) pide revisar el `README.md` de cada proyecto afectado e incluye la lista de revisión (regla y umbral, campos vacíos frente a cero, archivos y dependencias permitidos, pruebas reproducibles, comentarios con evidencia y decisión humana: aceptar, corregir o detener). Si añades una carpeta de proyecto nueva, créale un `README.md` y añádela a este índice.
