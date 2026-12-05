import csv
from pathlib import Path

REGLAS = {"unidades": 1, "cajas": 12}
CAMPOS = ("fila_origen", "id", "cantidad_original", "unidad_original",
          "unidades", "regla", "estado", "motivo")


def normalizar(filas):
    vistos = set()
    for numero, fila in enumerate(filas, start=2):
        pedido = fila["id"].strip()
        texto = fila["cantidad"].strip()
        unidad = fila["unidad"].strip().lower()
        salida = dict(fila_origen=numero, id=pedido, cantidad_original=fila["cantidad"],
                      unidad_original=fila["unidad"], unidades="", regla="",
                      estado="REVISIÓN", motivo="")
        if not pedido:
            salida["motivo"] = "Falta el identificador"
        elif pedido in vistos:
            salida["motivo"] = "Identificador repetido"
        elif not texto:
            salida["motivo"] = "Falta la cantidad"
        elif not texto.isascii() or not texto.isdecimal():
            salida["motivo"] = "La cantidad debe ser un entero no negativo"
        elif unidad not in REGLAS:
            salida["motivo"] = "Unidad fuera del diccionario"
        else:
            factor = REGLAS[unidad]
            salida.update(unidades=int(texto) * factor,
                          regla=f"{unidad} × {factor}", estado="ACEPTADO")
            vistos.add(pedido)
        yield salida


def escribir():
    with Path("lote.csv").open(encoding="utf-8-sig", newline="") as origen:
        filas = list(normalizar(csv.DictReader(origen)))
    for nombre, estado in (("normalizados.csv", "ACEPTADO"), ("revision.csv", "REVISIÓN")):
        with Path(nombre).open("w", encoding="utf-8-sig", newline="") as destino:
            tabla = csv.DictWriter(destino, fieldnames=CAMPOS)
            tabla.writeheader()
            tabla.writerows(fila for fila in filas if fila["estado"] == estado)


if __name__ == "__main__":
    escribir()
