"""Importador ficticio de contactos para practicar el método de revisión.

Uso: python importar.py LOTE.csv [--base contactos.csv]

Columnas del lote: nombre, email, telefono.
Obligatorios: nombre y email. El email identifica al contacto.
"""
import argparse
import csv
from pathlib import Path

CAMPOS = ("nombre", "email", "telefono")
OBLIGATORIOS = ("nombre", "email")


def clave(email: str) -> str:
    return email.strip().lower()


def leer_base(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class LoteIlegible(Exception):
    pass


def leer_lote(ruta: Path) -> list[dict]:
    # C1: utf-8-sig acepta UTF-8 con y sin BOM (Excel guarda con BOM).
    # C2: si no es UTF-8, se rechaza el lote entero con un mensaje claro.
    try:
        with ruta.open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except UnicodeDecodeError as error:
        raise LoteIlegible(
            f"{ruta.name} no está en UTF-8 (byte 0x{error.object[error.start]:02x}"
            f" en la posición {error.start}). Guárdalo como «CSV UTF-8»."
        ) from None


def importar(lote: Path, base: Path) -> dict:
    registros = leer_lote(lote)
    existentes = leer_base(base)
    vistos = {clave(c["email"]) for c in existentes}
    informe = {"filas": []}
    nuevos = []

    for fila, registro in enumerate(registros, start=2):
        datos = {c: (registro.get(c) or "").strip() for c in CAMPOS}
        faltan = [c for c in OBLIGATORIOS if not datos[c]]
        if faltan:
            informe["filas"].append((fila, "RECHAZADO", "falta " + ", ".join(faltan)))
            continue
        if clave(datos["email"]) in vistos:
            informe["filas"].append(
                (fila, "DUPLICADO", f"{datos['email']} ya existe, se omite")
            )
            continue
        vistos.add(clave(datos["email"]))
        nuevos.append(datos)
        informe["filas"].append((fila, "ACEPTADO", datos["nombre"]))

    if nuevos:
        escribir_cabecera = not base.exists()
        with base.open("a", encoding="utf-8", newline="") as f:
            escritor = csv.DictWriter(f, fieldnames=CAMPOS)
            if escribir_cabecera:
                escritor.writeheader()
            escritor.writerows(nuevos)

    informe["antes"] = len(existentes)
    informe["despues"] = len(existentes) + len(nuevos)
    return informe


def main() -> None:
    parser = argparse.ArgumentParser(description="Importador ficticio de contactos")
    parser.add_argument("lote", type=Path)
    parser.add_argument("--base", type=Path, default=Path("contactos.csv"))
    args = parser.parse_args()

    try:
        informe = importar(args.lote, args.base)
    except LoteIlegible as error:
        print(f"LOTE RECHAZADO: {error} No se ha importado nada.")
        raise SystemExit(2)
    # C3: el informe sigue el orden de las filas del lote.
    for fila, estado, detalle in informe["filas"]:
        print(f"{estado:<10} fila {fila}: {detalle}")
    print(f"Base: {informe['antes']} -> {informe['despues']} contactos")


if __name__ == "__main__":
    main()
