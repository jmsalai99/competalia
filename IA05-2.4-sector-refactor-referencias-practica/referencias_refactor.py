def normalizar(ref):
    return ref.strip().upper()

def tienda(ref):
    return "TD-" + normalizar(ref)

def almacen(ref):
    return "AL-" + normalizar(ref)
