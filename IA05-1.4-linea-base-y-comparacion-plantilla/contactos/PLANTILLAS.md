# Fichas editables del importador de contactos

## 1. Delimita el encargo

| Afirmación | Fuente | Estado | Efecto si cambia |
|---|---|---|---|
| El importador recibe un CSV con correo y nombre. | inicial/lote.csv | Hecho del ejercicio | Cambia el esquema de entrada. |
| Ya existe un contacto con el mismo correo que la primera fila del lote. | inicial/agenda.json e inicial/lote.csv | Hecho | Es un caso de contacto duplicado si se adopta el correo como identificador. |
| El correo sirve para identificar duplicados en este ejercicio. | Acordar la regla del contrato | Criterio por validar | Define qué filas se tratan como duplicado. |
| El duplicado debe conservar al contacto existente. | Decisión de producto | Pendiente hasta confirmación | Cambia qué se escribe en la agenda. |

**Objetivo**  
**Quién decide**  
**Decisiones excluidas**  
**Campos de entrada y salida por fila**  

Petición para copiar: abre «ENCARGO.txt».

## 2. Contrasta la propuesta y decide

| Caso | Entrada / evidencia | Comportamiento esperado tras confirmar la regla | Resultado observado |
|---|---|---|---|
| Duplicado | Primera fila y contacto ya guardado | Informa del duplicado y conserva a Alicia. | |
| Alta con tilde | Fila de Ángela | Guarda a Ángela con su nombre íntegro. | |
| Fila incompleta | Fila sin correo | Informa del motivo. La fila no toca la agenda. | |
| Segunda pasada | El mismo CSV por segunda vez | Sin cambios adicionales en la agenda. | |
| Archivo vacío | vacio.csv | Conserva la agenda. | |
| Comprobación de conjunto | Agenda antes y después | Solo añade el contacto válido previsto. | |

**Conclusiones con evidencia / total revisado**  
**Decisión pendiente o riesgo que impide aceptar**  
**Resultado de revisión (aceptar, corregir o detener)**  
**Variante para repetir**  
