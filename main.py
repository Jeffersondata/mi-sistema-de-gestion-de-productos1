#transferimos las clases que creamos
from inventario import Inventario
from producto import Producto
#esta es la raiz de main
def menu():
    #creamos un nuevo objeto inventario interno con subcarpetas
    inventario = Inventario()
    while True:
        print("\n--- REGISTRO DE INVENTARIO ---")
        print("1. Añadir producto ")
        print("2. Borrar producto ")
        print("3. Crear nuevo producto ")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Abandonar")

        opcion = input("Que opción prefieres: ")
#esta es la opcion 1: con sus subcarpetas
        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.agregar_producto(producto)
#es la opcion 2: que permite borrar los datos de producto a traves del get_id
        elif opcion == "2":
            id_producto = input("Ingrese ID a eliminar: ")
            inventario.eliminar_producto(id_producto)
#en esta opcion 3: permite crear nuevo producto, cantidad y precio con input y float
        elif opcion == "3":
            id_producto = input("Ingrese ID a actualizar: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            inventario.actualizar_producto(id_producto, cantidad, precio)
#llamamos por nombre a las subcarpetas con sus productos y precios
        elif opcion == "4":
            nombre = input("Ingrese nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)
#es donde se muestra el registro guardado de los productos
        elif opcion == "5":
            inventario.mostrar_productos()
# simplemente salimos porque no tiene subcarpetas internas declaradas.
        elif opcion == "6":
            print("Adios, nos vemos...")
            break

        else:
            print("Opción inválida.")
#punto de partida principal del programa
if __name__ == "__main__":
    menu()
