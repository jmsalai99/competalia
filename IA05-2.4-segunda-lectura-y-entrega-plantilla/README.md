# Generar una etiqueta de pedido

Requiere Python 3. Abre una terminal en la carpeta extraída. El primer argumento
es el canal (web o almacen). El segundo es la referencia; usa comillas si tiene
espacios. En Windows, usa py -3 si no reconoce python.

    python pedidos.py web " ab-12 "
    python pedidos.py almacen " ab-12 "
    python -m unittest -q

Las dos primeras salidas deben ser WEB-AB-12 y ALM-AB-12. Las tres pruebas deben
pasar. Una referencia vacía se rechaza; corrígela antes de repetir.

## Documentos de la práctica

- [Ficha de segunda lectura · Etiquetas](Ficha-segunda-lectura-etiquetas.md):
  salidas reales de estos comandos, comprobación del resumen y nota de versión.
- [Procedimiento para añadir un proyecto](Procedimiento-nuevo-proyecto.md):
  propuesta pendiente de aprobación.
- [Ficha de segunda lectura · Proyecto nuevo](Ficha-segunda-lectura-nuevo-proyecto.md):
  prueba de ese procedimiento frente a la versión anterior.
