# Ficha de segunda lectura · Etiquetas de pedido

Destinatario y situación: un compañero que necesita generar una etiqueta de
pedido y solo dispone de README.md. Comandos ejecutados en PowerShell (Windows,
Python 3.15.2), en una copia limpia extraída del último commit.

| Instrucción | Qué copié | Salida que obtuve | Aclaración que necesité |
| --- | --- | --- | --- |
| Etiqueta del canal web | `python pedidos.py web " ab-12 "` | `WEB-AB-12` (código 0) | Ninguna |
| Etiqueta del canal almacén | `python pedidos.py almacen " ab-12 "` | `ALM-AB-12` (código 0) | Ninguna |
| Pruebas del programa | `python -m unittest -q` | `Ran 3 tests` · `OK` (código 0) | Ninguna |

Instrucciones ejecutables sin aclaración / comprobadas: 3 / 3

Límite: los comandos los ejecutó Claude, que ya había leído pedidos.py. Falta que
los repita una persona que no conozca el programa.

| Afirmación original | Resumen | Evidencia verificable | ¿Conserva el significado? |
| --- | --- | --- | --- |
| «El primer argumento es el canal (web o almacen). El segundo es la referencia» | «El canal va primero. Después va la referencia» | La ayuda muestra `{web,almacen} codigo`. `web " ab-12 "` da `WEB-AB-12` (código 0); con el orden invertido, `invalid choice` (código 2) | Sí |
| «Una referencia vacía se rechaza; corrígela antes de repetir» | «Si la referencia está vacía, hay que corregirla antes de repetir» | `python pedidos.py web "  "` y `almacen "  "` dan `error: código vacío` (código 2), sin etiqueta. Con `web "ab-12"` sale `WEB-AB-12` (código 0) | Sí: mantiene la condición «si está vacía» y la obligación de corregir |

Afirmaciones conservadas / revisadas: 2 / 2

Decisión y motivo: propuesta, mantener las instrucciones de README.md y
Resumen-para-relevo.md sin cambios. Ningún comando necesitó aclaración y el resumen no cambia ninguna regla.
Falta la aprobación del responsable.

## Nota de versión

- Qué fallaba en el borrador: `python pedidos.py etiqueta --almacen AB-12` sale
  con código 2. «etiqueta» no es un canal (solo «web» o «almacen») y `--almacen`
  no existe como opción.
- Qué cambia en esta versión: ninguna instrucción ni regla. En README.md solo se
  añaden, al final, los enlaces a las fichas y al procedimiento nuevo.
  Resumen-para-relevo.md no cambia.
  README-borrador.md se conserva como versión anterior, con su error.
- Qué queda aprobado y con qué evidencia: nada todavía. Se propone aprobar
  README.md (3 / 3 instrucciones ejecutables, tres pruebas correctas) y
  Resumen-para-relevo.md (2 / 2 afirmaciones conservadas).
- Qué debe comprobar el responsable antes de extenderlo: que una persona que no
  conozca el programa ejecuta los tres comandos desde una copia limpia sin
  preguntar nada, y que el resumen se entrega junto a README.md, porque no nombra
  los canales ni explica las comillas.
