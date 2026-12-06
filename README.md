# Competalia · IA05 · Prácticas

Prácticas del módulo IA05 (lecciones 1.3, 1.4 y 2.1). Cada carpeta es un proyecto independiente con su propio `README.md`, que explica qué hay que hacer y enlaza el resto de su documentación. Todos los datos son ficticios.

## Lección 1.3

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Ramas y pull requests](IA05-1.3-ramas-y-pull-requests-practica/README.md) | Corregir la incidencia INC-013 (descuentos de más del 100 %) en una rama, con agentes de permisos limitados, revisión y fusión | [LEEME.md](IA05-1.3-ramas-y-pull-requests-practica/LEEME.md) |
| [Sección 6 · Trazabilidad y plantillas](IA05-1.3-seccion-6-trazabilidad-y-plantillas/README.md) | Normalizar un CSV de pedidos a unidades, conservando el origen de cada dato y separando lo aceptado de lo pendiente de revisión | [LEEME.md](IA05-1.3-seccion-6-trazabilidad-y-plantillas/LEEME.md) |
| [Una tarea de tu sector por una rama](IA05-1.3-sector-rama-con-fuentes-practica/README.md) | Demostración de una tarea delegada en una rama: una fuente versionada, un único archivo autorizado y una prueba antes y después | [Ficha.md](IA05-1.3-sector-rama-con-fuentes-practica/Ficha.md) |

## Lección 1.4 · Programa de presupuestos de la imprenta

Las tres prácticas usan el mismo programa: 100 copias cuestan 50 EUR con plazo normal y 70 EUR si no se indica plazo. Queda pendiente que el responsable del negocio decida si un pedido sin plazo debe pagar el recargo de urgencia.

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Imprenta IA05 1.4](imprenta-ia05-1.4/README.md) | La práctica principal: mapa del proyecto, pruebas de caracterización y el importador de contactos | [MAPA_PROYECTO.md](imprenta-ia05-1.4/MAPA_PROYECTO.md) |
| [Una práctica para seis perfiles](IA05-1.4-practica-seis-perfiles-v2/README.md) | Repetir el método en seis perfiles: backend, frontend, QA, DevOps, datos y soporte | [00-EMPIEZA-AQUI.md](IA05-1.4-practica-seis-perfiles-v2/00-EMPIEZA-AQUI.md) |
| [Reto · Cinco preguntas](IA05-1.4-reto-cinco-preguntas-imprenta-practica/README.md) | Las cinco preguntas que haría una persona recién incorporada, respondidas con pruebas | [Ficha.md](IA05-1.4-reto-cinco-preguntas-imprenta-practica/Ficha.md) |

## Lección 2.1

| Proyecto | De qué trata | Empieza por |
| --- | --- | --- |
| [Revisión de tres propuestas](IA05-2.1-final-revision-tres-pr-practica-v2/README.md) | Aplicar una lista de revisión a tres PR ficticias con un agente de solo lectura, comprobar cada comentario y repetir el método con tres cambios del repositorio | [Ficha.md](IA05-2.1-final-revision-tres-pr-practica-v2/Ficha.md) |
| [El punto crítico de tu sector](IA05-2.1-sector-revisar-catering-practica/README.md) | Un pedido de catering sin comensales se guardaba como 0 en lugar de conservar 12: reproducir el fallo con la entrada vacía, llevarlo a la lista de revisión citando la fuente y corregir el borrador | [Ficha.md](IA05-2.1-sector-revisar-catering-practica/Ficha.md) |
| [Reto · Cinco errores sutiles](IA05-2.1-reto-cinco-errores-sutiles-practica/README.md) | Afinar una lista de revisión de Python con una calculadora de pedidos cuya propuesta baja el umbral de descuento de 10 a 5 unidades, y quedarse solo con las observaciones verificables | [Ficha.md](IA05-2.1-reto-cinco-errores-sutiles-practica/Ficha.md) |

## Requisitos

- Python 3. Las prácticas de la imprenta necesitan Python 3.10 o posterior.
- Git.
- Para los pasos con agente, acceso autorizado a Claude Code. Siempre es opcional.

## Contribuir

Trabaja en una rama y abre una pull request contra `main`. La [plantilla de pull request](.github/pull_request_template.md) pide revisar el `README.md` de cada proyecto afectado e incluye la lista de revisión (regla y umbral, campos vacíos frente a cero, archivos y dependencias permitidos, pruebas reproducibles, comentarios con evidencia y decisión humana: aceptar, corregir o detener). Si añades una carpeta de proyecto nueva, créale un `README.md` y añádela a este índice.
