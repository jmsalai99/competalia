# IA05 2.4 · Cierra una refactorización de punta a punta

Extrae el ZIP, abre una terminal aquí y usa Python 3.
1. Ejecuta python cierre.py refactor. Elimina la duplicación del caso de pedidos; se conservan las funciones públicas.
2. Ejecuta python cierre.py documentacion. Se repiten las mismas pruebas en el original y la copia con el cambio. Los comandos del README deben conservar los prefijos.
3. Ejecuta python cierre.py deuda. Completa el informe con lo resuelto, la evidencia y la siguiente decisión pequeña. Deja pendiente el formato del tercer canal hasta recibir ejemplos.
4. En tu caso real pide a otra persona que repita las instrucciones desde una extracción limpia. Registra las aclaraciones que necesitó.

| Deuda | Cambio realizado | Evidencia | Pendiente | Próximo paso y responsable |
| --- | --- | --- | --- | --- |
| Limpieza y validación de la referencia duplicadas en `publicar_web` y `publicar_almacen` | Extraída a `normalizar_codigo` en `pedidos-refactor.py`; las dos funciones públicas conservan nombre, firma y prefijos | `python cierre.py documentacion`: `WEB-AB-12` y `ALM-AB-12` con los comandos del README, y 3 pruebas correctas en el original y en la copia con el cambio (incluye el rechazo de códigos vacíos) | Formato del tercer canal: no se extiende el diseño hasta recibir ejemplos | Obtener un ejemplo válido y uno inválido del tercer canal. Responsable propuesto: coordinación del almacén. Fecha por acordar |

## Aclaraciones previstas (paso 4)

Son dudas previstas por Claude en un ensayo desde una extracción limpia. No son el registro del paso 4: falta que otra persona repita las instrucciones y anotar las aclaraciones que necesite.

- **«Extrae el ZIP»**: la carpeta no contiene ningún ZIP; hay que indicar de dónde se obtiene.
- **«Elimina la duplicación» (paso 1)**: no hay que editar código. El cambio ya está en `pedidos-refactor.py` y el comando solo muestra las diferencias.
- **Diferencias cortadas (paso 1)**: `cierre.py refactor` muestra solo las 20 primeras líneas y se interrumpe a mitad de `publicar_almacen`. No es un error.
- **`pedidos.py` sigue duplicado**: se conserva como base de comparación. La limpieza compartida que menciona el informe solo está en `pedidos-refactor.py`.
- **«El README» (paso 2)**: es el archivo `README-revisado.md`.
- **Tabla de deuda (paso 3)**: la ficha no indica que el informe se completa en esta tabla.
- **Acentos en la terminal**: con salida UTF-8 se ven bien; no se ha probado en una consola de Windows con otra codificación.
