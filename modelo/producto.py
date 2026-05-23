class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nombre(self):
        return self.__nombre

    @property
    def precio(self):
        return self.__precio

    @property
    def stock(self):
        return self.__stock

    def hay_stock(self, cantidad):
        return self.__stock >= cantidad

    def modificar_stock(self, cantidad):
        """
        cantidad positiva -> aumenta stock
        cantidad negativa -> reduce stock
        """
        if self.__stock + cantidad < 0:
            print(f"No hay suficiente stock de {self.__nombre}")
            return False

        self.__stock += cantidad
        return True

    def mostrar_info(self):
        print(f"Código: {self.__codigo}")
        print(f"Nombre: {self.__nombre}")
        print(f"Precio: ${self.__precio}")
        print(f"Stock: {self.__stock}")