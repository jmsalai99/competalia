"""Adaptador de solo clasificación para los ejercicios con datos ficticios."""
import csv
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import unicodedata
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
MODEL = os.getenv("IA05_MODELO", "sonnet")
API = "claude-code"
CATEGORIES = ("pedido", "factura", "incidencia", "revisión")
CLASS_SYSTEM = (
    "Clasifica el mensaje en español con un solo campo categoria. "
    "pedido si consulta un envío o pedido; factura si pide factura; incidencia si hay daño o avería; "
    "revisión si faltan datos o si pertenece a varias categorías. Nunca tramites nada."
)
CLASS_SCHEMA = {
    "type": "object",
    "properties": {"categoria": {"type": "string", "enum": list(CATEGORIES)}},
    "required": ["categoria"],
    "additionalProperties": False,
}

class ProviderUnavailable(Exception):
    """El proveedor no pudo completar la clasificación."""

def normalized(text):
    return "".join(char for char in unicodedata.normalize("NFD", text.casefold())
                   if unicodedata.category(char) != "Mn")

def classify(message, endpoint=API):
    if endpoint != API:
        # El reto de disponibilidad usa exclusivamente un puerto local reservado.
        with urlopen(endpoint, timeout=1):
            raise ProviderUnavailable("Se esperaba un puerto local sin servicio.")
    executable = shutil.which("claude")
    if executable is None:
        raise ProviderUnavailable("Abre Claude Code con una cuenta autorizada.")
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("ANTHROPIC_") and key not in {
                       "CLAUDECODE", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX",
                       "CLAUDE_CODE_USE_FOUNDRY"}}
    environment["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
    try:
        job = subprocess.run(
            [executable, "-p", "--model", MODEL, "--effort", "low", "--tools", "",
             "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
             "--output-format", "json", "--json-schema", json.dumps(CLASS_SCHEMA)],
            input=CLASS_SYSTEM + "\nMensaje de prueba: " + message, encoding="utf-8",
            capture_output=True, timeout=55, cwd=HERE, env=environment,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), check=True)
        payload = json.loads(job.stdout)
        proposal = payload["structured_output"]
        if payload.get("is_error") or proposal.get("categoria") not in CATEGORIES:
            raise ValueError("clasificación inválida")
    except (subprocess.SubprocessError, OSError, ValueError, KeyError, TypeError) as error:
        raise ProviderUnavailable("Claude Code no devolvió una clasificación válida.") from error
    usage = payload.get("usage", {})
    models = list(payload.get("modelUsage", {}))
    return proposal, {
        "entrada": usage.get("input_tokens"),
        "salida": usage.get("output_tokens"),
        "lectura_cache": usage.get("cache_read_input_tokens"),
        "escritura_cache": usage.get("cache_creation_input_tokens"),
        "modelo": models[0] if len(models) == 1 else " / ".join(models) or MODEL,
    }

def route_message(message, proposal):
    words = set(re.findall(r"\w+", normalized(message)))
    indicators = {
        "pedido": {"pedido", "envio", "seguimiento", "llega"},
        "factura": {"factura", "facturas"},
        "incidencia": {"rota", "rotas", "roto", "averia", "dano", "danada", "danado",
                       "funcionar", "mojada", "abierto"},
    }
    matches = {category for category, terms in indicators.items() if words & terms}
    return proposal if matches == {proposal} else "revisión"


def read_cases(file):
    with (HERE / file).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


