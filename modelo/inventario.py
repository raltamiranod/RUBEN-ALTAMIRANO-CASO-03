from modelo.producto import Producto

class Inventario:
    def __init__(self):
        self.__productos = []

    def agregar_producto(self, producto):
        self.__productos.append(producto)
        print(f"Producto '{producto.nombre}' agregado al inventario")

    def buscar_producto(self, codigo):
        for producto in self.__productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_stock(self, codigo, cantidad):
        producto = self.buscar_producto(codigo)

        if producto is None:
            print("Producto no encontrado")
            return

        if producto.modificar_stock(cantidad):
            print("Stock actualizado correctamente")

    def consultar_stock(self, codigo):
        producto = self.buscar_producto(codigo)

        if producto:
            return producto.stock

        return None

    def mostrar_productos(self):
        print("\n--- INVENTARIO ---")
        for producto in self.__productos:
            producto.mostrar_info()
            print("------------------")
