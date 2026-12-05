"""Comprobaciones del ejercicio. Ejecutar desde la rama que se quiere revisar."""
import argparse
from decimal import Decimal
from calculadora_pedidos import descuento

CASOS = {
    "exceso": (101, None),
    "normal": (15, Decimal("85.00")),
    "tope": (100, Decimal("0.00")),
}


def probar(nombre):
    porcentaje, esperado = CASOS[nombre]
    try:
        resultado = descuento("100", porcentaje)
    except ValueError:
        resultado = None
    esperado_texto = "rechazo" if esperado is None else f"{esperado} EUR"
    observado = "rechazo" if resultado is None else f"{resultado} EUR"
    pasa = resultado == esperado
    estado = "OK" if pasa else "FALLO"
    print(f"{estado:5} {porcentaje:3} % | esperado: {esperado_texto:9} | observado: {observado}")
    return pasa


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("casos", nargs="*", choices=[*CASOS, "todos"])
    nombres = parser.parse_args().casos
    resultados = [probar(caso) for caso in (CASOS if nombres == ["todos"] else nombres)]
    raise SystemExit(0 if resultados and all(resultados) else 1)

