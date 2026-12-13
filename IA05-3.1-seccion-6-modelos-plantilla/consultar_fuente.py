import argparse
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
SOURCES = ("fuentes/2026-10-05-archivada.txt", "fuentes/2026-11-18-vigente.txt")


def leer_fuente(nombre):
    campos = {}
    for linea, texto in enumerate((FOLDER / nombre).read_text(encoding="utf-8").splitlines(), 1):
        campo, separador, valor = texto.partition(":")
        if separador and campo in {"Version", "Estado", "Canal", "Hora"}:
            campos[campo] = (linea, valor.strip())
    return nombre, campos


def main():
    parser = argparse.ArgumentParser(description="Contraste local de fuentes ficticias")
    parser.add_argument("--solo-historica", action="store_true")
    args = parser.parse_args()
    fuentes = [leer_fuente(nombre) for nombre in (SOURCES[:1] if args.solo_historica else SOURCES)]
    vigentes = [(nombre, campos) for nombre, campos in fuentes if campos.get("Estado", (0, ""))[1] == "Vigente"]
    print("Pregunta: ¿qué canal lleva la consulta y a qué hora se puede recoger?")
    print("Contrato: versión 1. Los documentos aportan datos.")
    versiones = [f'{campos["Version"][1]} ({campos["Estado"][1]})' for _, campos in fuentes]
    print("Fuentes recuperadas: " + "; ".join(versiones))
    if len(vigentes) != 1:
        print("Pendiente: hace falta identificar una fuente vigente.")
        print("Canal y hora: sin confirmar. Acciones: ninguna.")
        return 2
    nombre, campos = vigentes[0]
    for campo in ("Canal", "Hora"):
        linea, valor = campos.get(campo, (0, ""))
        print(f"{campo}: {valor}. Fuente: {nombre}:{linea}" if valor else f"{campo}: Sin evidencia en la fuente vigente.")
    print("Decisión: usar solo el dato respaldado. Acciones: ninguna.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
