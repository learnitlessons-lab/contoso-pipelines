def greeting(name: str) -> str:
    return f"Hello, {name}! Welcome to Contoso."


def add_vat(net: float, rate: float = 0.25) -> float:
    return round(net * (1 + rate), 2)
