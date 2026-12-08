
import csv
import os

ARCHIVO = "productos.csv"



d
def cargar_productos():
    productos = []

    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                productos.append(fila)

    else:
        # Crear el archivo CSV si no existe
        guardar_productos(productos)
        print("Archivo CSV:", os.path.abspath(ARCHIVO))

    return productos



def guardar_productos(productos):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        campos = ["id", "nombre", "precio", "stock", "estado"]

        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(productos)


def ver_productos(productos):
    print("\n--- PRODUCTOS DISPONIBLES ---")

    encontrados = False

    for producto in productos:
        if producto["estado"] == "activo":
            print("-------------------------")
            print("ID:", producto["id"])
            print("Nombre:", producto["nombre"])
            print("Precio: $", producto["precio"])
            print("Stock:", producto["stock"])
            encontrados = True

    if not encontrados:
        print("No hay productos disponibles.")



def agregar_producto(productos):
    print("\n--- AGREGAR PRODUCTO ---")

    nombre = input("Nombre del producto: ")

    try:
        precio = float(input("Precio: "))
        stock = int(input("Cantidad de stock: "))

        if precio < 0 or stock < 0:
            print("El precio y el stock no pueden ser negativos.")
            return

    except ValueError:
        print("Error: ingresá valores numéricos válidos.")
        return

    nuevo_id = max(
        [int(p["id"]) for p in productos],
        default=0
    ) + 1

    nuevo_producto = {
        "id": str(nuevo_id),
        "nombre": nombre,
        "precio": str(precio),
        "stock": str(stock),
        "estado": "activo"
    }

    productos.append(nuevo_producto)
    guardar_productos(productos)

    print("¡Producto agregado correctamente!")



def modificar_stock(productos):
    print("\n--- MODIFICAR STOCK ---")

    try:
        id_producto = input("Ingresá el ID del producto: ")

        for producto in productos:
            if producto["id"] == id_producto and producto["estado"] == "activo":

                nuevo_stock = int(input("Nuevo stock: "))

                if nuevo_stock < 0:
                    print("El stock no puede ser negativo.")
                    return

                producto["stock"] = str(nuevo_stock)

                guardar_productos(productos)

                print("Stock actualizado correctamente.")
                return

        print("Producto no encontrado.")

    except ValueError:
        print("Ingresá un número válido.")


# 6. Eliminar producto (cambiar estado)
def eliminar_producto(productos):
    print("\n--- ELIMINAR PRODUCTO ---")

    id_producto = input("Ingresá el ID del producto: ")

    for producto in productos:
        if producto["id"] == id_producto and producto["estado"] == "activo":

            producto["estado"] = "inactivo"

            guardar_productos(productos)

            print("Producto desactivado correctamente.")
            return

    print("Producto no encontrado.")



def menu():
    productos = cargar_productos()

    while True:
        print("\n==============================")
        print(" SISTEMA DE GESTIÓN DE PRODUCTOS")
        print("==============================")
        print("1. Ver productos disponibles")
        print("2. Agregar producto")
        print("3. Modificar stock")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("\nSeleccioná una opción: ")

        if opcion == "1":
            ver_productos(productos)

        elif opcion == "2":
            agregar_producto(productos)

        elif opcion == "3":
            modificar_stock(productos)

        elif opcion == "4":
            eliminar_producto(productos)

        elif opcion == "5":
            print("¡Gracias por utilizar el sistema!")
            break

        else:
            print("Opción incorrecta. Intentá nuevamente.")



if __name__ == "__main__":
    menu()
