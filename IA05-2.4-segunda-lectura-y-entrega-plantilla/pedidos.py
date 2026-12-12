import argparse

def publicar_web(codigo):
    limpio = codigo.strip().upper()
    if not limpio:
        raise ValueError("código vacío")
    return "WEB-" + limpio

def publicar_almacen(codigo):
    limpio = codigo.strip().upper()
    if not limpio:
        raise ValueError("código vacío")
    return "ALM-" + limpio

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
