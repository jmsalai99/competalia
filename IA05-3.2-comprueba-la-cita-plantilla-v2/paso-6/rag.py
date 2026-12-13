"""Envía solo el contexto recuperado y verifica citas y abstenciones."""
import argparse
import json
from pathlib import Path

from practica import ROOT, index_documents, load_cases, retrieve

INSTRUCTIONS = (
    "Eres un asistente de soporte. Responde cada pregunta únicamente a partir de su propia evidencia autorizada. "
    "Si evidencia es null, escribe exactamente «No consta» en respuesta y null en cita. "
    "Si hay evidencia, redacta una respuesta breve en español y cita el archivo, la sección y el pasaje literal que recibiste. "
    "No uses otros casos como evidencia ni conocimiento externo. Devuelve solo un array JSON, con claves id, respuesta y cita; "
    "cita es un objeto archivo, seccion y pasaje, o null. Conserva el orden y los doce identificadores."
)


def recuperar():
    policy = json.loads((ROOT / "criterio-revisado.json").read_text(encoding="utf-8"))
    docs = index_documents()
    contexts = []
    for row in load_cases():
        doc = retrieve(docs, row["pregunta"], row["perfil"], policy["coincidencia_modelo_exacta"])
        evidence = {"archivo": doc.path.name, "seccion": doc.section, "pasaje": doc.passage} if doc else None
        contexts.append({"id": row["id"], "pregunta": row["pregunta"], "evidencia": evidence})
    return contexts


def preparar(contextos):
    data = json.dumps(contextos, ensure_ascii=False, indent=2)
    (ROOT / "PETICION.txt").write_text(INSTRUCTIONS + "\n\n" + data, encoding="utf-8")
    (ROOT / "contexto.json").write_text(data + "\n", encoding="utf-8")
    print(f"{len(contextos)} preguntas: abre PETICION.txt y pega el mismo texto a cada asistente.")


def verificar(path, contextos):
    result = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(result, dict):
        model = result["modelo"]
        replies = result["respuestas"]
    else:
        model = path.name
        replies = result
    expected = [entry["id"] for entry in contextos]
    if not isinstance(replies, list) or not all(isinstance(row, dict) for row in replies):
        raise ValueError("Se esperaba un array de objetos.")
    if [row.get("id") for row in replies] != expected:
        raise ValueError("Los identificadores deben aparecer una vez y en el mismo orden.")
    cited = 0
    withheld = 0
    errors = []
    for reply, original in zip(replies, contextos):
        valid_keys = set(reply) == {"id", "respuesta", "cita"}
        answer = reply.get("respuesta")
        evidence = original["evidencia"]
        if not valid_keys or not isinstance(answer, str) or not answer.strip():
            errors.append(f"{original['id']}: formato de respuesta inválido.")
        elif evidence is None:
            if answer == "No consta" and reply["cita"] is None:
                withheld += 1
            else:
                errors.append(f"{original['id']}: una consulta sin una fuente autorizada debe abstenerse.")
        elif reply["cita"] == evidence and answer != "No consta":
            cited += 1
        else:
            errors.append(f"{original['id']}: falta la cita exacta del contexto autorizado.")
    total_sources = sum(entry["evidencia"] is not None for entry in contextos)
    total_none = len(contextos) - total_sources
    print(f"{model}: citas exactas {cited}/{total_sources} | abstenciones correctas {withheld}/{total_none}")
    for error in errors:
        print(error)
    return not errors


def presentar(contextos):
    for identifier in ("C1", "N1"):
        case = next(row for row in contextos if row["id"] == identifier)
        print(f"{case['id']}: {case['pregunta']}")
        evidence = case["evidencia"]
        if evidence:
            print(f"  {evidence['archivo']} {evidence['seccion']}: {evidence['pasaje']}")
        else:
            print("  Sin evidencia autorizada. Respuesta esperada: No consta.")


def respuestas(path):
    report = json.loads(path.read_text(encoding="utf-8-sig"))
    print(report["modelo"])
    for item in report["respuestas"]:
        if item["id"] not in ("C1", "N1"):
            continue
        print(f"{item['id']}: {item['respuesta']}")
        evidence = item["cita"]
        if evidence:
            print(f"  {evidence['archivo']} {evidence['seccion']}: {evidence['pasaje']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modo", choices=("preparar", "fuentes", "verificar", "respuestas"))
    parser.add_argument("archivos", nargs="*", type=Path)
    args = parser.parse_args()
    contexts = recuperar()
    if args.modo == "preparar":
        preparar(contexts)
    elif args.modo == "fuentes":
        presentar(contexts)
    elif not args.archivos:
        parser.error("Indica al menos un archivo de respuestas.")
    elif args.modo == "respuestas":
        for path in args.archivos:
            respuestas(path)
    else:
        all_passed = True
        for path in args.archivos:
            try:
                all_passed &= verificar(path, contexts)
            except (OSError, KeyError, ValueError) as error:
                print(f"{path}: {error}")
                all_passed = False
        return 0 if all_passed else 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())