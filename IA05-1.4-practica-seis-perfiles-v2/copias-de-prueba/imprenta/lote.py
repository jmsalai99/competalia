from presupuesto import calcular

pedidos = {"A-01": (100, "normal"), "A-02": (100, None)}
for pedido, (copias, plazo) in pedidos.items():
    total = calcular(copias, plazo)
    print(f"{pedido}: {total / 100:.2f} EUR")
