# IA05 2.2 · Realiza un cambio con pruebas primero

Extrae el ZIP y abre una terminal aquí con Python 3. El ejercicio mantiene la implementación de partida y prueba el cambio en una copia.
1. Ejecuta python cierre.py antes. Dos casos fallan y un código ya normalizado pasa.
2. Abre Contrato.txt y CLAUDE.md. Si tienes acceso autorizado a Claude Code, ejecuta python cierre.py revisar para pedir un reemplazo de la función en solo lectura. Si no usas esa ruta, revisa la respuesta guardada del rodaje.
3. Ejecuta python cierre.py despues. Solo se aplica la propuesta sencilla de este ejercicio y se repite la misma suite. El hash del fichero de pruebas permanece estable.
4. En tu equipo, revisa el contrato y las pruebas antes de delegar. Documenta el alcance y quién puede ampliar la implementación.

| Caso | Esperado antes de editar | Evidencia previa | Evidencia final | Pruebas intactas |
| --- | --- | --- | --- | --- |
| `" ab-12 "` → `"AB-12"` (espacios y minúsculas) | Falla | FAIL (`cierre.py antes`) | ok (`cierre.py despues`) | Sí: SHA-256 `a6e673b9…8c7dca` igual antes y después |
| `"  "` → `""` (entrada vacía) | Falla | FAIL | ok | Sí |
| `"AB-12"` → `"AB-12"` (código ya normalizado) | Pasa | ok | ok | Sí |

## Revisión del contrato y las pruebas

- Cada regla del contrato tiene una prueba: quitar espacios y pasar a mayúsculas (`test_espacios_y_minusculas`), entrada solo con espacios (`test_entrada_vacia`) y código ya normalizado sin cambios (`test_codigo_existente`).
- Huecos: el contrato no dice qué pasa con `None`, con otros tipos ni con espacios internos (`"ab 12"`), y ninguna prueba los cubre.

## Alcance

- Se modifica solo `referencias.py`, función `normalizar_referencia`. Cambio aprobado: `return valor.strip().upper()`.
- `test_referencias.py` queda congelado. Se ejecuta la misma suite antes y después y se comprueba su SHA-256.
- El agente trabaja en solo lectura (Read, Glob, Grep) y devuelve una propuesta. La aplica y valida una persona.
- Queda fuera del alcance: entradas que no sean cadenas (`None`, números), espacios internos, otros formatos de referencia y cualquier otro fichero.

## Quién puede ampliar la implementación

- Solo puede ampliarla [responsable del contrato / rol], y primero tiene que actualizar `Contrato.txt` y añadir las pruebas nuevas.
- Una propuesta que no coincida con el cambio aprobado se rechaza (`cierre.py despues` la para) hasta que alguien la revise.