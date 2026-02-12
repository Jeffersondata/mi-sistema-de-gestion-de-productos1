#añadimos y declaramos la clase producto y creamos la clase inventario
from producto import Producto
class Inventario:
    #__init__ crea una carpeta interna vacia para guardar productos
    def __init__(self):
        self.productos = []
#este metodo es para añadir nuevos productos
    def agregar_producto(self, producto):
        #este metodo sirve para verificar que el ID no exista
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: El ID ya existe.")
                return
            #se creo una opcion para agregar productos si no existen
        self.productos.append(producto)
        print("Producto añadido correctamente.")
# aki se crea una opcion para eliminar producto por ID
    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("Producto borrado.")
                return
        print("Producto no encontrado.")
#en este metodo sirve para crear nuevas cantidades y precios de los productos
    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                print("Producto nuevo.")
                return
        print("Producto no disponible.")
#este metodo crea varias opciones para buscar los productos con sus nombres
    def buscar_por_nombre(self, nombre):
        encontrados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                encontrados.append(p)

        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print("No existen productos.")
# este metodo crea la opcion para mostrar los productos disponibles o no
    def mostrar_productos(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            for p in self.productos:
                print(p)
