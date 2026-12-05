# Copias de prueba · IA05 1.4

Estas son las copias que se usaron el 05/12/2026 para los seis perfiles (ver `../PERFILES/` y `../PLANTILLA.md`). Todos los datos son ficticios y los correos usan el dominio reservado `example.invalid`. Las copias no modifican el código original. Las pruebas son de caracterización: describen la conducta observada, no una regla aprobada.

| Carpeta | Qué es | Perfiles |
|---|---|---|
| `imprenta/` | `app.py`, `lote.py` y `presupuesto.py` del ZIP, más `test_caracterizacion.py` (50,00 € con plazo normal y 70,00 € sin plazo) | 01, 02, 03, 04, 06 |
| `importacion_contactos/` | Copia de `imprenta-ia05-1.4/importacion_contactos/importar.py` (commit `554ff9a`) con su base ficticia de 2 contactos, los lotes de cada perfil y `test_caracterizacion.py` | 01, 03, 04, 05, 06 |
| `formulario/` | Formulario estático de prueba con los campos del importador y la captura `email-vacio.png` | 02 |
| `otra-carpeta/` | El `contactos.csv` que el importador creó al ejecutarlo sin `--base` desde otra carpeta (evidencia del perfil 04) | 04 |

## Lotes del importador

| Lote | Perfil | Qué prueba |
|---|---|---|
| `peticion_completa.csv` / `peticion_sin_telefono.csv` | 01 Backend | La misma petición con y sin la columna opcional `telefono` |
| `form_vs_importador.csv` | 02 Frontend | Nombre de solo espacios y email `abc`, los valores que el navegador deja pasar o bloquea |
| `fila_incompleta.csv`, `fila_limite.csv`, `fila_sin_telefono.csv`, `fila_con_blanco.csv` | 05 Datos | Email vacío, solo con espacios o en una fila corta, una fila sin teléfono y la numeración con una línea en blanco |
| `ticket_reproduce.csv` / `ticket_funciona.csv` | 06 Soporte | `JOSE.NUNEZ@…` (da DUPLICADO) frente a un email distinto (se acepta) |
| `caso_*.csv` | — | Casos originales del importador, copiados tal cual |

## Cómo repetirlo

Ejecuta cada línea desde `copias-de-prueba/`. Con el importador, usa siempre una base desechable con `--base` para no alterar `contactos.csv`:

```
(cd imprenta && python -m unittest test_caracterizacion -v)
(cd importacion_contactos && python -m unittest test_caracterizacion -v)
(cd importacion_contactos && python importar.py fila_incompleta.csv --base base_prueba.csv)
```

Borra `base_prueba.csv` después de cada ejecución. Los perfiles 04 (DevOps) y 06 (Soporte) usan la base `contactos.csv` de la copia. Si la modificas, la versión de partida tiene la huella SHA256 `4603e09a0474…`: es la misma que `imprenta-ia05-1.4/importacion_contactos/contactos.csv`.

Para el formulario: `cd formulario && python -m http.server 8765 --bind 127.0.0.1` y abre `http://127.0.0.1:8765/`.
