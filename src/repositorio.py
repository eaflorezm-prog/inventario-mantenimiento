
def obtener_productos(conexion):
    """
    Consulta únicamente los campos necesarios
    para gestionar el inventario.
    """
    consulta = """
        SELECT id, nombre, cantidad
        FROM productos
    """

    return conexion.query(consulta)
