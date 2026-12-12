import argparse

def normalizar_codigo(codigo):
    limpio = codigo.strip().upper()
    if not limpio:
        raise ValueError("código vacío")
    return limpio


def publicar_web(codigo):
    return "WEB-" + normalizar_codigo(codigo)


def publicar_almacen(codigo):
    return "ALM-" + normalizar_codigo(codigo)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description="Generar etiqueta de pedido")
    cli.add_argument("canal", choices=("web", "almacen"))
    cli.add_argument("codigo")
    args = cli.parse_args()
    publicar = {"web": publicar_web, "almacen": publicar_almacen}
    try:
        print(publicar[args.canal](args.codigo))
    except ValueError as error:
        cli.error(str(error))
