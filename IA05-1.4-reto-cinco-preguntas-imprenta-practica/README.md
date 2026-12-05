# Imprenta de ejemplo

Calcula el presupuesto de un encargo de impresión a partir del número de copias y del plazo. Los datos son ficticios.

Necesitas Python 3.10 o posterior. Solo usa la biblioteca estándar.

## Qué hay que hacer

Esta práctica (IA05 1.4) consiste en formular las cinco preguntas que haría una persona recién incorporada a la imprenta y responderlas con pruebas:

```
python reto.py mapa        # qué archivos cubren la ejecución, el cálculo y el lote
python reto.py revisar     # Claude Code formula las cinco preguntas (solo lectura)
python reto.py comprobar   # ejecuta los tres comandos y muestra 50 y 70 EUR
```

## Documentación

| Archivo | Contenido |
| --- | --- |
| [Ficha.md](Ficha.md) | Los pasos de la práctica y la tabla con las cinco respuestas, sus pruebas y el pendiente |
| [Cinco-preguntas.md](Cinco-preguntas.md) | Las cinco preguntas con sus respuestas, según el enunciado |
| [Solicitud.txt](Solicitud.txt) | El encargo que `reto.py revisar` envía a Claude Code |
| Este README | Cómo funciona el programa, dónde se aplica el recargo, el pendiente de negocio y el registro de la comprobación |

## Cómo se ejecuta

```
python app.py 100                  # Presupuesto: 70.00 EUR
python app.py 100 --plazo normal   # Presupuesto: 50.00 EUR
python lote.py                     # A-01: 50.00 EUR / A-02: 70.00 EUR
```

- `copias` es obligatorio y debe ser un número entero.
- `--plazo` es opcional y admite `normal` o `urgente` (`app.py:5-8`).

## Cómo se calcula el precio

Todo el cálculo está en `calcular(copias, plazo)`, en `presupuesto.py`. Devuelve el importe en céntimos.

| Concepto | Importe | Dónde |
| --- | --- | --- |
| Precio por copia | 50 céntimos | `presupuesto.py:3` |
| Recargo por plazo urgente | 2000 céntimos (20 EUR) | `presupuesto.py:4-5` |
| Plazo no indicado | Se cobra como urgente | `presupuesto.py:2` |

Por eso, 100 copias cuestan 50.00 EUR con plazo normal y 70.00 EUR sin plazo.

## Dónde se aplica el recargo

Solo `presupuesto.py` aplica el recargo. Lo hace dentro de la función `calcular`:

```python
plazo = plazo or "urgente"      # presupuesto.py:2  sin plazo → urgente
...
if plazo == "urgente":          # presupuesto.py:4
    return base + 2000          # presupuesto.py:5  +20 EUR
```

- `app.py` no aplica el recargo. Solo acepta `normal` o `urgente` (`app.py:7`) y pasa el plazo a `calcular`.
- `lote.py` tampoco lo aplica. Llama a `calcular` con el plazo de cada pedido (`lote.py:5`).
- Comprobación: `grep -n -E "2000|urgente" app.py presupuesto.py lote.py` solo encuentra el importe `2000` en `presupuesto.py:5`.

Cualquier cambio en el recargo, o en lo que pasa cuando no se indica plazo, se hace en `presupuesto.py` y afecta a la aplicación y al lote a la vez.

## El lote

`lote.py` importa la misma función `calcular` (`lote.py:1`) y la aplica a dos pedidos escritos en el código (`lote.py:3`): A-01 con plazo normal y A-02 sin plazo. Cualquier cambio en `calcular` afecta a la vez a `app.py` y a `lote.py`.

## Pendiente de negocio

**¿Hay que mantener el recargo de urgencia cuando el pedido no indica plazo?**

Hoy, un pedido sin plazo paga 20 EUR más, porque el valor por defecto es `urgente` (`presupuesto.py:2`). No se sabe si es una regla del negocio o un efecto no buscado.

Estado: **pendiente de confirmar**. No está documentado si la regla es necesaria.

- Responsable: el responsable del negocio de la imprenta.
- Qué hay que confirmar:
  1. Si hace falta esta regla, es decir, si un pedido sin plazo debe cobrarse como urgente.
  2. Si no hace falta, qué plazo se aplica cuando no se indica ninguno.
- Mientras tanto, no cambies `presupuesto.py:2` ni `presupuesto.py:4-5`.

## Registro de la práctica

Comprobado el 5 de diciembre de 2026 con Python 3.15.2. `python reto.py comprobar` terminó sin errores (código de salida 0):

```
> python app.py 100 --plazo normal
Presupuesto: 50.00 EUR
> python app.py 100
Presupuesto: 70.00 EUR
> python lote.py
A-01: 50.00 EUR
A-02: 70.00 EUR
Respuestas registradas en Cinco-preguntas.md
```

Comprobaciones adicionales:

| Comando | Resultado | Qué confirma |
| --- | --- | --- |
| `python app.py 100 --plazo urgente` | `Presupuesto: 70.00 EUR` | Omitir el plazo cuesta lo mismo que pedirlo urgente. |
| `python app.py 100 --plazo rapido` | Error de `argparse`, código de salida 2 | Solo se aceptan `normal` y `urgente`. |
| `python reto.py mapa` | Muestra `app.py:3`, `presupuesto.py:1`, `presupuesto.py:5` y `lote.py:1` | Coincide con las referencias de este documento. |
| `git diff HEAD -- app.py presupuesto.py lote.py` | Sin cambios | La práctica no ha modificado el programa. |

El mensaje "Respuestas registradas en Cinco-preguntas.md" solo se muestra en pantalla: `reto.py:25` no escribe en ningún archivo.

Pendiente de negocio: confirmar el valor por defecto antes de cambiarlo.
