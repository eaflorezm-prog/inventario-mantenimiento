
def clasificar_stock(cantidad):
    """
    Determina el estado de un producto
    según la cantidad disponible.
    """
    if cantidad < 5:
        return "Bajo stock"

    return "OK"
