import argparse
import lab

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("habitual","excepcion","registro"))
args=parser.parse_args()
facts={"habitual":[("Pedidos v2","En tránsito")],
       "excepcion":[("Pedidos v2","En tránsito"),("Nota de almacén v1","Entregado")]}
if args.paso=="registro":
    print("Registro: EX-31 · dos versiones con estados incompatibles.")
    print("Estado del ticket: en revisión de soporte. No se confirmó la entrega.")
    print("Recuperación: contrastar el estado con la persona responsable.")
    print("Regla pendiente: qué fuente prevalece cuando discrepan.")
else:
    sources=facts[args.paso]
    message="¿Cuál es el estado de mi pedido LO-204?"
    print("Entrada:",message)
    for source,status in sources:
        print(f"Fuente: {source} | estado: {status}")
    if len({status for _,status in sources})!=1:
        print("DETENER: fuentes contradictorias. Llamadas al proveedor: 0.")
        print("Derivación: revisión de soporte.")
    else:
        proposal,_=lab.classify(message)
        print("Claude Code, ruta validada:",lab.route_message(message,proposal["categoria"]))
        print("Estado devuelto desde la fuente:",sources[0][1])
