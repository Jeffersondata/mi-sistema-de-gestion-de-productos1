#clase del producto con sus respectivas variables self
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        #aplicamos encapsulamiento
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Aki estan los valores de la encapsulación
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_cantidad(self):
        return self.__cantidad

    def get_precio(self):
        return self.__precio

    # aki se cambian los atributos privados de encapsulamiento
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_cantidad(self, cantidad):
        self.__cantidad = cantidad

    def set_precio(self, precio):
        self.__precio = precio
#el metodo _str_ sirve para imprimir los codigos de los objetos a la consola
    def __str__(self):
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Cantidad: {self.__cantidad} | Precio: ${self.__precio}"
