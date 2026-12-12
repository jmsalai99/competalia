# IA05 2.4 · Refactor de referencias: registro del cambio

Práctica de refactorización de la limpieza de referencias de los canales tienda y almacén. Las instrucciones originales están en [Ficha.md](Ficha.md); este documento recoge qué se hizo, cómo repetirlo y qué queda pendiente.

## Cómo reproducirlo

Abre una terminal dentro de esta carpeta (no en la raíz del repositorio) con Python 3 y ejecuta, en orden:

```
python sector.py base
python sector.py refactor
python sector.py verificar
```

| Paso | Qué muestra |
| --- | --- |
| `base` | El código original y el contrato que debe mantenerse. |
| `refactor` | El diff entre `referencias_base.py` y `referencias_refactor.py`. |
| `verificar` | La comparación de la propuesta contra la base; se detiene con un `assert` si alguna salida difiere. |

## Registro

### Situación

En [referencias_base.py](referencias_base.py), `tienda` y `almacen` repiten la misma limpieza, `ref.strip().upper()` (quitar espacios de los extremos y pasar a mayúsculas). Solo difieren en el prefijo. Un cambio en la regla obligaría a tocar las dos funciones, que podrían divergir.

### Propuesta

En [referencias_refactor.py](referencias_refactor.py) la limpieza pasa a una única función, `normalizar(ref)`, que llaman los dos canales. Cada prefijo se queda en su función de canal: `TD-` en `tienda` y `AL-` en `almacen`.

### Evidencia

`python sector.py verificar` termina sin fallos con las dos entradas que trae el script:

| Entrada | `tienda` | `almacen` |
| --- | --- | --- |
| `' cr-12 '` | `TD-CR-12` | `AL-CR-12` |
| `'A4'` | `TD-A4` | `AL-A4` |

Además se compararon base y propuesta con cuatro entradas que el script no cubre. Las salidas coinciden en todas:

| Entrada nueva | `tienda` | `almacen` |
| --- | --- | --- |
| `'  td-7 x '` | `TD-TD-7 X` | `AL-TD-7 X` |
| `''` | `TD-` | `AL-` |
| `'\tñu-3\n'` | `TD-ÑU-3` | `AL-ÑU-3` |
| `'al-9'` | `TD-AL-9` | `AL-AL-9` |

#### Comparación antes y después

Las mismas 12 llamadas (6 entradas por 2 canales) se ejecutaron sobre el código de antes (`referencias_base.py`) y el de después (`referencias_refactor.py`). La comparación línea a línea de las dos salidas no encontró ninguna diferencia:

| Entrada | `tienda` antes | `tienda` después | `almacen` antes | `almacen` después |
| --- | --- | --- | --- | --- |
| `' cr-12 '` | `TD-CR-12` | `TD-CR-12` | `AL-CR-12` | `AL-CR-12` |
| `'A4'` | `TD-A4` | `TD-A4` | `AL-A4` | `AL-A4` |
| `'  td-7 x '` | `TD-TD-7 X` | `TD-TD-7 X` | `AL-TD-7 X` | `AL-TD-7 X` |
| `''` | `TD-` | `TD-` | `AL-` | `AL-` |
| `'\tñu-3\n'` | `TD-ÑU-3` | `TD-ÑU-3` | `AL-ÑU-3` | `AL-ÑU-3` |
| `'al-9'` | `TD-AL-9` | `TD-AL-9` | `AL-AL-9` | `AL-AL-9` |

Esto cubre solo estas seis entradas; no demuestra la equivalencia para cualquier referencia.

Para repetir esta comparación con otra entrada, sustituye el valor de la lista:

```
python -c "import referencias_base as b, referencias_refactor as r; [print(c, repr(v), getattr(r,c)(v), getattr(b,c)(v)==getattr(r,c)(v)) for v in ['al-9'] for c in ('tienda','almacen')]"
```

### Dudas

- **Otros canales:** no está validado que sus formatos admitan esta normalización. `normalizar` es un nombre público nuevo y quien lo reutilice heredará la regla.
- **Prefijo duplicado:** una referencia que ya trae prefijo lo recibe otra vez (`TD-TD-7 X`, `AL-AL-9`).
- **Referencia vacía:** se acepta y devuelve solo el prefijo (`TD-`).
- **Espacios interiores:** se conservan (`TD-7 X`).

Los tres últimos son comportamientos heredados de la base, no efectos del refactor. El refactor los mantiene a propósito, porque su objetivo es no cambiar ninguna salida.

### Fuente aprobada

El contrato que imprime `python sector.py base`: "conservar los prefijos TD- y AL-". La práctica no aporta otra fuente, así que las dudas anteriores no tienen todavía quien las decida.

## Pendiente

- **Relevo:** falta que otra persona ejecute estas instrucciones, anote qué aclaración necesitó y revise el cambio con una entrada nueva.
- **Formatos de otros canales:** falta validarlos y nombrar un responsable.
- **Tabla "Mi caso":** la tabla final de [Ficha.md](Ficha.md) está sin rellenar; requiere un caso real del puesto de trabajo.
