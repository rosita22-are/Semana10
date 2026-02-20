import os

class Producto:
    """
    Clase que representa un producto en el inventario.
    """
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def __str__(self):
        return f"{self.nombre} - Precio: ${self.precio:.2f} - Cantidad: {self.cantidad}"


class Inventario:
    """
    Clase que gestiona el inventario y la manipulación del archivo.
    """
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """
        Carga los productos desde el archivo.
        Si el archivo no existe, lo crea.
        Maneja posibles errores de lectura.
        """
        try:
            if not os.path.exists(self.archivo):
                # Crear archivo si no existe
                with open(self.archivo, "w") as f:
                    pass
                print(" Archivo de inventario creado correctamente.")
                return

            with open(self.archivo, "r") as f:
                for linea in f:
                    try:
                        nombre, precio, cantidad = linea.strip().split(",")
                        self.productos[nombre] = Producto(
                            nombre, float(precio), int(cantidad)
                        )
                    except ValueError:
                        print("⚠ Línea corrupta ignorada en el archivo.")

            print("✅ Inventario cargado correctamente desde el archivo.")

        except PermissionError:
            print("Error: No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar el archivo: {e}")

    def guardar_en_archivo(self):
        """
        Guarda todos los productos en el archivo.
        Maneja posibles errores de escritura.
        """
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos.values():
                    f.write(f"{producto.nombre},{producto.precio},{producto.cantidad}\n")
            print("Cambios guardados correctamente en el archivo.")

        except PermissionError:
            print(" Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f" Error inesperado al guardar el archivo: {e}")

    def agregar_producto(self, nombre, precio, cantidad):
        """
        Agrega un nuevo producto al inventario y actualiza el archivo.
        """
        if nombre in self.productos:
            print("⚠ El producto ya existe.")
        else:
            self.productos[nombre] = Producto(nombre, precio, cantidad)
            self.guardar_en_archivo()
            print("Producto agregado exitosamente.")

    def actualizar_producto(self, nombre, precio, cantidad):
        """
        Actualiza un producto existente.
        """
        if nombre in self.productos:
            self.productos[nombre].precio = precio
            self.productos[nombre].cantidad = cantidad
            self.guardar_en_archivo()
            print("Producto actualizado correctamente.")
        else:
            print(" Producto no encontrado.")

    def eliminar_producto(self, nombre):
        """
        Elimina un producto del inventario.
        """
        if nombre in self.productos:
            del self.productos[nombre]
            self.guardar_en_archivo()
            print("🗑 Producto eliminado correctamente.")
        else:
            print(" Producto no encontrado.")

    def mostrar_inventario(self):
        """
        Muestra todos los productos del inventario.
        """
        if not self.productos:
            print("📭 El inventario está vacío.")
        else:
            print(" INVENTARIO ACTUAL:")
            for producto in self.productos.values():
                print(producto)


# ==============================
# Interfaz de Usuario en Consola
# ==============================

def menu():
    inventario = Inventario()

    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Mostrar inventario")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inventario.mostrar_inventario()

        elif opcion == "2":
            try:
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                inventario.agregar_producto(nombre, precio, cantidad)
            except ValueError:
                print(" Error: Precio y cantidad deben ser números válidos.")

        elif opcion == "3":
            try:
                nombre = input("Nombre del producto a actualizar: ")
                precio = float(input("Nuevo precio: "))
                cantidad = int(input("Nueva cantidad: "))
                inventario.actualizar_producto(nombre, precio, cantidad)
            except ValueError:
                print(" Error: Precio y cantidad deben ser números válidos.")

        elif opcion == "4":
            nombre = input("Nombre del producto a eliminar: ")
            inventario.eliminar_producto(nombre)

        elif opcion == "5":
            print(" Saliendo del sistema...")
            break

        else:
            print(" Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu()
