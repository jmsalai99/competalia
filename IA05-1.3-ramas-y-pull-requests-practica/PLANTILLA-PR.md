# INC-013 · Rechazar descuentos fuera del intervalo 0–100 %

## Qué cambia
- Archivo: `calculadora_pedidos.py` (2 líneas añadidas en `descuento`).
- `descuento()` lanza `ValueError("El descuento debe estar entre 0 y 100 %")`
  si el porcentaje es menor que 0 o mayor que 100. Ambos límites siguen
  siendo válidos.
- La ventana ya mostraba los `ValueError` en la tarjeta inferior. Ahora, con
  un descuento fuera de rango, muestra «Entrada rechazada» y el mensaje.
- La fórmula y el redondeo al céntimo (ROUND_HALF_UP, regla P-02) no cambian.

## Por qué
INC-013: con 100 € y 101 % la calculadora devolvía un total de −1,00 €.
La persona usuaria veía un importe negativo sin ningún aviso, en contra de la
regla P-01 (descuentos enteros del 0 % al 100 %, ambos incluidos).

## Validación
Comando ejecutado en la rama del cambio:

```
python validar.py exceso normal
OK    101 % | esperado: rechazo   | observado: rechazo
OK     15 % | esperado: 85.00 EUR | observado: 85.00 EUR
```

Código de salida: 0. `git diff --check` no muestra errores.

Tras la petición del revisor (probar 100 % sobre 100 €):

```
python validar.py todos
OK    101 % | esperado: rechazo   | observado: rechazo
OK     15 % | esperado: 85.00 EUR | observado: 85.00 EUR
OK    100 % | esperado: 0.00 EUR  | observado: 0.00 EUR
```

Código de salida: 0. El límite de 100 % se acepta y da 0,00 €.
No queda ningún caso pendiente.

## Riesgos
- Límites: −1 % y 101 % deben rechazarse, y 0 % y 100 % deben aceptarse.
  Los cuatro están probados. 101 % y 100 % con `validar.py` (ver Validación).
  −1 % y 0 % rellenando los campos de la ventana desde código: −1 % muestra
  «Entrada rechazada» y 0 % da 100,00 €. No tienen caso en `validar.py`.
- Compatibilidad: cualquier código que llamara a `descuento()` con
  porcentajes fuera de rango recibe ahora `ValueError` en lugar de un
  importe. Dentro de la práctica no hay otros usos.
- Alcance: solo cambia `calculadora_pedidos.py`. `AYUDA.md` (tarea 014) va en
  otra rama, y `REVISION.md` no se toca.
- Para revisar: `git diff -U1 main...HEAD` y `python validar.py todos`.

## Uso de IA
- Herramienta: Claude Code, modo restringido (`--permission-mode dontAsk`,
  solo `Read` y `Edit`), con `permiso-a.json` y el encargo de `ENCARGO-A.txt`.
- Alcance: implementó la comprobación del intervalo en
  `calculadora_pedidos.py` y redactó esta descripción.
- Revisión humana: revisar el diff, comprobar que `REVISION.md` no ha
  cambiado y repetir las pruebas antes de aprobar.
