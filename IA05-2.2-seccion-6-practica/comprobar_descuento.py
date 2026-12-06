from decimal import Decimal, ROUND_DOWN, ROUND_HALF_EVEN


CENTIMO = Decimal("0.01")
FACTOR_CON_DESCUENTO = Decimal("0.90")


def total_sin_redondear(cantidad, precio_unitario, aplicar_descuento):
    if cantidad < 0:
        raise ValueError("cantidad negativa")
    subtotal = cantidad * precio_unitario
    if aplicar_descuento and cantidad >= 10:
        return subtotal * FACTOR_CON_DESCUENTO
    return subtotal


def main():
    print("Ejemplo local: versión anterior sin descuento y propuesta del 10 %.")
    for cantidad in (9, 10, 12):
        precio = Decimal("10.00")
        anterior = total_sin_redondear(cantidad, precio, False)
        propuesta = total_sin_redondear(cantidad, precio, True)
        print(f"{cantidad} x {precio:.2f} EUR | anterior: {anterior:.2f} | propuesta: {propuesta:.2f}")
    try:
        total_sin_redondear(-1, Decimal("10.00"), True)
    except ValueError as error:
        print(f"-1 unidades | rechazo: {error}")

    importe = total_sin_redondear(11, Decimal("0.05"), True)
    par = importe.quantize(CENTIMO, rounding=ROUND_HALF_EVEN)
    abajo = importe.quantize(CENTIMO, rounding=ROUND_DOWN)
    print(f"11 x 0.05 x 0.90 = {importe:.3f} EUR sin redondear")
    print(f"A céntimos: mitad al par = {par:.2f} EUR | hacia abajo = {abajo:.2f} EUR")

    subtotal = Decimal("10.00")
    descuento_fijo = Decimal("1.00")
    fijo_primero = (subtotal - descuento_fijo) * FACTOR_CON_DESCUENTO
    porcentaje_primero = subtotal * FACTOR_CON_DESCUENTO - descuento_fijo
    print(f"Con dos descuentos: fijo primero = {fijo_primero:.2f} EUR | porcentaje primero = {porcentaje_primero:.2f} EUR")
    print("Decisión: redondeo y orden pendientes de aprobación contractual.")


if __name__ == "__main__":
    main()
