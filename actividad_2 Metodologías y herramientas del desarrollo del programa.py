# Actividad 2. Sistema modular de ventas para una papeleria


# Procedimiento: saluda al cliente (no devuelve ningun valor)
def mostrar_bienvenida(nombre):
    print("----------------------------------------")
    print(f"Hola, {nombre}. Bienvenido(a) a la papelería.")
    print("----------------------------------------")


# Funcion: recibe precio y cantidad, y devuelve el importe
def calcular_subtotal(precio, cantidad):
    importe = precio * cantidad
    return importe


def main():
    # Datos del cliente
    nombre_cliente = input("Ingrese el nombre del cliente:\n")
    mostrar_bienvenida(nombre_cliente)

    # Registro de los tres productos
    precio1 = float(input("Producto 1 - Precio:\n"))
    cantidad1 = int(input("Producto 1 - Cantidad:\n"))

    precio2 = float(input("Producto 2 - Precio:\n"))
    cantidad2 = int(input("Producto 2 - Cantidad:\n"))

    precio3 = float(input("Producto 3 - Precio:\n"))
    cantidad3 = int(input("Producto 3 - Cantidad:\n"))

    # Se reutiliza la misma funcion para cada producto
    subtotal1 = calcular_subtotal(precio1, cantidad1)
    subtotal2 = calcular_subtotal(precio2, cantidad2)
    subtotal3 = calcular_subtotal(precio3, cantidad3)

    total_general = subtotal1 + subtotal2 + subtotal3

    # Resumen de la compra
    print()
    print("========== RESUMEN DE COMPRA ==========")
    print(f"Cliente: {nombre_cliente}")
    print(f"Subtotal producto 1: ${subtotal1:.2f}")
    print(f"Subtotal producto 2: ${subtotal2:.2f}")
    print(f"Subtotal producto 3: ${subtotal3:.2f}")
    print(f"TOTAL GENERAL: ${total_general:.2f}")
    print("Gracias por su compra.")


if __name__ == "__main__":
    main()
