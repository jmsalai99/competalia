from decimal import Decimal, ROUND_HALF_EVEN

unidades = 10
precio = Decimal("0.05")
factor = Decimal("0.90")
centimo = Decimal("0.01")

total = (unidades * precio * factor).quantize(centimo, rounding=ROUND_HALF_EVEN)
por_unidad = (precio * factor).quantize(centimo, rounding=ROUND_HALF_EVEN)
print(f"10 x 0.05 x 0.90; redondeo al final: {total} EUR")
print(f"10 x {por_unidad}; redondeo por unidad: {unidades * por_unidad} EUR")
