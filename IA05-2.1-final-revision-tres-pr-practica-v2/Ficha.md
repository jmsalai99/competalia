# IA05 2.1 · Pasa la lista de revisión a tres propuestas

Extrae el ZIP y abre una terminal aquí con Python 3. Los tres cambios son borradores ficticios. El script no abre una PR remota ni instala paquetes.
1. Ejecuta python cierre.py plantilla. Lleva Plantilla-PR.md a tu flujo de revisión.
2. Lee Cambios.txt y Solicitud.txt. Si tienes acceso autorizado a Claude Code, ejecuta python cierre.py revisar. La orden reutilizable revisa los tres cambios en lectura.
3. Ejecuta python cierre.py contrastar. Comprueba los importes, la lista de dependencias y el comando de ayuda. Marca qué comentarios aportan evidencia y qué decisión tomas.
4. Adapta la solicitud a tres cambios autorizados de tu proyecto. Repite la comprobación humana antes de aceptar.

| PR | Comentario | Cómo se confirmó | ¿Útil? | Decisión |
| --- | --- | --- | --- | --- |
| PR-01 | El umbral baja de `>= 10` a `>= 5`; con 5 unidades a 10 EUR saldrían 45 EUR en vez de 50 EUR. Volver a `>= 10`. | `cierre.py contrastar`: 8 unidades → 72 EUR, esperado 80 EUR. Recalculado a mano: de 5 a 9 unidades la candidata cobra un 10 % menos; con 10 unidades las dos dan 90 EUR. | Sí: cita la regla y el umbral, da un importe que se puede comprobar y una petición concreta. | Corregir (pedir cambios) |
| PR-02 | Añade `paquete-catering-demo==1.0` y solo está autorizada la biblioteca estándar. Quitar la dependencia. | Comparado a mano: `Dependencias-candidatas.txt` solo contiene `paquete-catering-demo==1.0`, `Cambios.txt` solo autoriza la biblioteca estándar y `importlib.util.find_spec` no encuentra el paquete. (`cierre.py contrastar` solo comprueba que la lista no esté vacía.) | Sí: contrasta con la lista permitida y pide quitarla. | Corregir (pedir cambios) |
| PR-03 | El README propone `python calcular.py --ayuda`, igual que el contrato de CLI, y no cambia código. Aceptar. | `python calcular.py --ayuda` devuelve «Ayuda local: indica el número de comensales.» y termina con código 0. `cierre.py contrastar` también lo da por bueno. | En parte: el agente acierta, pero solo comparó el README con el contrato de CLI y no ejecutó el comando. La evidencia la aporta la comprobación humana. | Aceptar |

## Paso 4 · Tres cambios autorizados del proyecto

Solicitud: `Solicitud-proyecto.txt`. Cambios y reglas: `Cambios-proyecto.txt`. Orden: `python cierre.py revisar --solicitud Solicitud-proyecto.txt --salida Respuesta-proyecto.txt`.

| PR | Comentario | Cómo se confirmó | ¿Útil? | Decisión |
| --- | --- | --- | --- | --- |
| PR-A · plantilla de PR | Añade los cinco puntos de `Plantilla-PR.md` sin quitar secciones. No pudo confirmar las secciones que quedan fuera del diff. Aceptar. | `grep "^## "`: siguen las seis secciones anteriores y hay dos nuevas. Hay cuatro casillas en negrita más aceptar, corregir y detener. | Sí: cita líneas del diff y dice lo que no pudo comprobar. | Aceptar |
| PR-B · README raíz | Describe la plantilla tal como queda y el enlace funciona («git status lo muestra como modificado»). Aceptar. | `test -f .github/pull_request_template.md`: el archivo existe. | En parte: la conclusión es correcta, pero la evidencia es inventada, porque el agente no podía ejecutar `git status`. | Aceptar |
| PR-C · tabla de la ficha | PR-02: la fila atribuye a `cierre.py` una comprobación que no hace. PR-03: la fila dice que «la herramienta» no ejecutó el comando. Pedir cambios. | `sed -n 24,37p cierre.py`: en PR-02 solo hay `assert deps`, así que el primer comentario es cierto. El segundo es una mala lectura, porque la fila hablaba del agente, pero la frase era ambigua. Las dos filas quedan corregidas y comprobadas otra vez. | Sí en PR-02. En parte en PR-03: no acierta el motivo, pero señala una frase ambigua. | Corregir y, tras la corrección, aceptar |
