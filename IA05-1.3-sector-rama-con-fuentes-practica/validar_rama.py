import csv
from pathlib import Path
from normalizar import normalizar

with (Path(__file__).parent/"entradas.csv").open(encoding="utf-8-sig",newline="") as stream:
    cases=list(csv.DictReader(stream))
okay=True
for row in cases:
    result=normalizar(row["dato"])
    expected=row["esperado"]
    print(f'{row["id"]} · entrada {row["dato"]!r} · esperado {expected!r} · salida {result!r}')
    okay=okay and result==expected
raise SystemExit(0 if okay else 1)
