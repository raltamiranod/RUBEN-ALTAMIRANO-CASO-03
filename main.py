from modelo.producto import Producto
from modelo.inventario import Inventario


def main():
    # Crear inventario
    inventario = Inventario()

    # Crear productos
    producto1 = Producto("P001", "Cuaderno", 2.50, 20)
    producto2 = Producto("P002", "Lápiz", 0.50, 50)
    producto3 = Producto("P003", "Borrador", 0.75, 15)

    # Agregar productos al inventario
    inventario.agregar_producto(producto1)
    inventario.agregar_producto(producto2)
    inventario.agregar_producto(producto3)

    # Aumentar stock
    inventario.actualizar_stock("P001", 10)

    # Reducir stock
    inventario.actualizar_stock("P002", -20)

    # Mostrar stock final
    stock = inventario.consultar_stock("P001")
    print(f"Stock final del producto P001: {stock}")

    # Mostrar productos
    inventario.mostrar_productos()


if __name__ == "__main__":
    main()
