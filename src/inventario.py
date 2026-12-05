
from .repositorio import obtener_productos
from .servicios import clasificar_stock


def obtener_inventario(conexion):
    """
    Obtiene y organiza la información del inventario.
    """
    productos = obtener_productos(conexion)

    inventario = []

    for producto in productos:
        inventario.append({
            "id": producto["id"],
            "nombre": producto["nombre"],
            "cantidad": producto["cantidad"],
            "estado": clasificar_stock(producto["cantidad"])
        })

    return inventario
