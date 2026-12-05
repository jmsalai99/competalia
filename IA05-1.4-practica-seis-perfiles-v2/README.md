# IA05 1.4 · Una práctica para seis perfiles

Se parte del programa de presupuestos de la imprenta (datos ficticios). Hay que observar su conducta, contrastarla con el mapa de un agente de solo lectura y aplicar el mismo método a un caso equivalente en cada uno de seis perfiles técnicos.

## Qué hay que hacer

1. Ejecutar la imprenta y guardar las salidas:
   ```
   python app.py 100 --plazo normal   # 50.00 EUR
   python app.py 100                  # 70.00 EUR (sin plazo, se cobra como urgente)
   python lote.py
   ```
2. Pedir el mapa a un agente autorizado con [ENCARGO-SECTOR.txt](ENCARGO-SECTOR.txt) y comprobar sus citas en el código.
3. Rellenar [PLANTILLA.md](PLANTILLA.md): comparar la prueba manual con la asistida.
4. Elegir una ficha de perfil y repetir el método con un proceso del trabajo propio, sobre una copia con datos ficticios.

Pendiente de negocio: decidir si un pedido sin plazo debe pagar el recargo de urgencia.

## Documentación

| Archivo | Contenido |
| --- | --- |
| [00-EMPIEZA-AQUI.md](00-EMPIEZA-AQUI.md) | El punto de partida y el índice de perfiles |
| [PLANTILLA.md](PLANTILLA.md) | Los resultados de la prueba manual y la asistida, y la variante por perfil |
| [ENCARGO-SECTOR.txt](ENCARGO-SECTOR.txt) | El encargo para el agente de solo lectura |
| [copias-de-prueba/LEEME.md](copias-de-prueba/LEEME.md) | Las copias, los lotes y las pruebas usadas en cada perfil, y cómo repetirlas |

### Perfiles

- [01 · Backend](PERFILES/01-backend.md): un campo opcional en una solicitud.
- [02 · Frontend](PERFILES/02-frontend.md): un formulario con un valor vacío.
- [03 · QA y testing](PERFILES/03-qa.md): dos pruebas de caracterización.
- [04 · DevOps e infraestructura](PERFILES/04-devops.md): un valor opcional de configuración.
- [05 · Ingeniería de datos](PERFILES/05-datos.md): una fila incompleta en un lote.
- [06 · Soporte de segundo nivel](PERFILES/06-soporte.md): un ticket que se puede reproducir.

## Código

- [app.py](app.py): la entrada por línea de comandos.
- [presupuesto.py](presupuesto.py): el cálculo y el recargo.
- [lote.py](lote.py): dos pedidos fijos que usan el mismo cálculo.
