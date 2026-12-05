
import unittest

from unittest.mock import Mock

from src.servicios import clasificar_stock
from src.inventario import obtener_inventario


class TestInventario(unittest.TestCase):

    def test_bajo_stock(self):
        resultado = clasificar_stock(3)
        self.assertEqual(resultado, "Bajo stock")

    def test_stock_normal(self):
        resultado = clasificar_stock(10)
        self.assertEqual(resultado, "OK")

    def test_obtener_inventario(self):
        conexion = Mock()

        conexion.query.return_value = [
            {
                "id": 1,
                "nombre": "Teclado",
                "cantidad": 3
            },
            {
                "id": 2,
                "nombre": "Mouse",
                "cantidad": 10
            }
        ]

        resultado = obtener_inventario(conexion)

        self.assertEqual(len(resultado), 2)
        self.assertEqual(resultado[0]["estado"], "Bajo stock")
        self.assertEqual(resultado[1]["estado"], "OK")

    def test_consulta_optimizada(self):
        conexion = Mock()
        conexion.query.return_value = []

        obtener_inventario(conexion)

        consulta = conexion.query.call_args[0][0]

        self.assertIn(
            "SELECT id, nombre, cantidad",
            consulta
        )

        self.assertNotIn("SELECT *", consulta)


if __name__ == "__main__":
    unittest.main()
