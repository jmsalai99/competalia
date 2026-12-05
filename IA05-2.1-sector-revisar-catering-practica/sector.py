import argparse

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("fuente","comparar","decision"))
args=parser.parse_args()

def propuesta(original,entrada):
    # F1, línea 2: si la modificación no indica comensales, se conserva el pedido.
    return original if entrada=="" else int(entrada)

def esperado(original,entrada):
    return original if entrada=="" else int(entrada)

if args.paso=="fuente":
    print("F1 · Regla ficticia de catering v1, línea 2.")
    print("Si la modificación no indica comensales, conserva el pedido existente.")
    print("Pedido original P-018: 12 comensales.")
elif args.paso=="comparar":
    for entrada in ("8",""):
        old=12
        obtained=propuesta(old,entrada)
        reference=esperado(old,entrada)
        estado="COINCIDE" if obtained==reference else "DISCREPANCIA"
        print(f"Entrada {entrada!r}: propuesta {obtained}; según F1 {reference}; {estado}.")
else:
    print("Lista de revisión: comprueba campos vacíos antes de guardar una modificación.")
    print("Fuente: F1, línea 2. Reproducción: python sector.py comparar")
    print("Decisión: cambios aplicados. Con la entrada vacía, el borrador conserva 12 comensales; falta que una persona acepte.")
