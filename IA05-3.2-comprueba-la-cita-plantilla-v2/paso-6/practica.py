import argparse
from collections import Counter
import csv
from dataclasses import dataclass
import json
from math import sqrt
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
TOPICS = {
    "filtro": ("filtro", "filtros", "limpieza"),
    "reinicio": ("reiniciar", "reinicio", "restablecer"),
    "diagnostico": ("diagnostico", "servicio"),
}
HEADER = re.compile(
    r"^## (BR-\d+) · (§\d+) (.+) \((público|técnico)\)$"
)


@dataclass
class Document:
    path: Path
    model: str
    section: str
    permission: str
    passage: str
    terms: Counter


def concepts(text):
    folded = unicodedata.normalize("NFD", text.casefold())
    normalized = "".join(ch for ch in folded if unicodedata.category(ch) != "Mn")
    terms = re.findall(r"[\w-]+", normalized)
    return Counter(topic for topic, aliases in TOPICS.items() for term in terms if term in aliases)


def cosine(left, right):
    if not left or not right:
        return 0
    return sum(left[key] * right[key] for key in left) / sqrt(
        sum(n * n for n in left.values()) * sum(n * n for n in right.values())
    )


def index_documents():
    documents = []
    for path in sorted(ROOT.glob("[0-9][0-9]-*.md")):
        lines = [line.strip() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
        found = HEADER.fullmatch(lines[1]) if len(lines) == 3 else None
        if not found:
            raise ValueError(f"{path.name}: se espera título, cabecera de sección y un pasaje.")
        model, section, label, permission = found.groups()
        passage = lines[2]
        documents.append(Document(path, model, section, permission, passage, concepts(f"{label} {passage}")))
    return documents


def retrieve(documents, question, role, exact_model):
    identifier = re.search(r"\bBR-\d+\b", question.upper())
    query = concepts(question)
    if len(query) != 1:
        return None
    candidates = []
    for document in documents:
        if document.permission not in {"público", role}:
            continue
        if exact_model and (identifier is None or identifier.group() != document.model):
            continue
        score = cosine(query, document.terms)
        if score >= 0.8:
            candidates.append((score, document))
    return max(candidates, key=lambda match: match[0])[1] if candidates else None


def load_cases():
    with (ROOT / "consultas.csv").open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def check(documents, cases, exact_model):
    correct = 0
    for case in cases:
        match = retrieve(documents, case["pregunta"], case["perfil"], exact_model)
        source = match.path.name if match else ""
        passage = match.passage if match else ""
        success = (source, passage) == (case["fuente"], case["pasaje"])
        correct += success
        flag = "OK" if success else "FALLO"
        if match:
            print(f"{flag} {case['id']}: {source} {match.section} | {passage}")
        else:
            print(f"{flag} {case['id']}: {case['pregunta']} → No consta")
    return correct


def main():
    parser = argparse.ArgumentParser(description="Laboratorio local de recuperación con citas")
    parser.add_argument("modo", choices=("inicial", "verificar", "ausencias"))
    args = parser.parse_args()
    policy_name = "criterio-inicial.json" if args.modo == "inicial" else "criterio-revisado.json"
    policy = json.loads((ROOT / policy_name).read_text(encoding="utf-8-sig"))
    exact_model = policy["coincidencia_modelo_exacta"]
    documents = index_documents()
    cases = load_cases()
    print(f"Índice de Markdown: {len(documents)} documentos | Criterio: {policy_name}")
    print(f"Modelo exacto: {'sí' if exact_model else 'no'} | Solo pasajes autorizados")
    if args.modo == "inicial":
        case = cases[0]
        print(case["pregunta"])
        count = check(documents, [case], exact_model)
        if count == 0:
            print(f"Esperado: {case['fuente']} | {case['pasaje']}")
            print("FALLO: el BR-4 necesita su propio manual.")
            return 2
        return 0
    cases = [case for case in cases if bool(case["fuente"]) == (args.modo == "verificar")]
    if not cases:
        parser.error("consultas.csv no contiene casos de este tipo.")
    count = check(documents, cases, exact_model)
    if args.modo == "verificar":
        print(f"{count}/{len(cases)} citas y pasajes comprobados.")
    else:
        print(f"{count}/{len(cases)} consultas sin fuente quedan sin respuesta.")
    return 0 if count == len(cases) else 2


if __name__ == "__main__":
    raise SystemExit(main())
