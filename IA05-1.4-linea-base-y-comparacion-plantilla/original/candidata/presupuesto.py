def calcular(copias: int, plazo: str | None) -> int:
    plazo = plazo or "urgente"
    base = copias * 50
    if plazo == "urgente":
        return base + 2000
    return base
