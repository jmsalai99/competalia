from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path

from importar import importar

RAIZ = Path(__file__).resolve().parent


def probar(archivo, agenda):
    salida = StringIO()
    with redirect_stdout(salida):
        resultado = importar(RAIZ / archivo, agenda.copy())
    return resultado, salida.getvalue().splitlines()


inicial = json.loads((RAIZ / "agenda.json").read_text(encoding="utf-8"))
primera, filas = probar("lote.csv", inicial)
segunda, repetidas = probar("lote.csv", primera)
vacia, filas_vacias = probar("vacio.csv", inicial)
esperada = {**inicial, "ventas@example.test": "Ángela"}
controles = {
    "Duplicado -> conserva Alicia": primera["pedidos@example.test"] == "Alicia",
    "Alta normal -> Ángela": primera.get("ventas@example.test") == "Ángela",
    "Informe por fila": filas == [
        "Fila 2: DUPLICADA", "Fila 3: CREADA", "Fila 4: INCOMPLETA"
    ],
    "Repetición -> ningún cambio": segunda == primera and repetidas == [
        "Fila 2: DUPLICADA", "Fila 3: DUPLICADA", "Fila 4: INCOMPLETA"
    ],
    "CSV vacío -> agenda igual": vacia == inicial and not filas_vacias,
    "Agenda final -> solo el alta prevista": primera == esperada,
}
for etiqueta, pasa in controles.items():
    print(f"{'OK' if pasa else 'FALLO'}  {etiqueta}")
raise SystemExit(0 if all(controles.values()) else 1)
