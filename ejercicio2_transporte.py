# Ejercicio 2. Sistema de calculo de tarifas de transporte

def MostrarRutas():
    print("===== RUTAS DISPONIBLES =====")
    print("1. Jalpan - Querétaro ($300)")
    print("2. Jalpan - Pinal de Amoles ($150)")
    print("3. Jalpan - Landa de Matamoros ($100)")


def NombreRuta(ruta):
    if ruta == 1:
        return "Jalpan - Querétaro"
    elif ruta == 2:
        return "Jalpan - Pinal de Amoles"
    else:
        return "Jalpan - Landa de Matamoros"


def ObtenerTarifa(ruta):
    if ruta == 1:
        return 300
    elif ruta == 2:
        return 150
    elif ruta == 3:
        return 100
    else:
        return 0


def CalcularTotal(tarifa, pasajeros):
    total = tarifa * pasajeros
    if pasajeros >= 5:
        total = total - total * 10 / 100
    return total


def MostrarBoleto(ruta, pasajeros, subtotal, descuento, total):
    print("\n========== BOLETO ==========")
    print("Ruta:     ", NombreRuta(ruta))
    print("Pasajeros:", pasajeros)
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Descuento: ${descuento:.2f}")
    print(f"Total:     ${total:.2f}")


def LeerEntero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
        except ValueError:
            pass
        print("Dato no válido, intente de nuevo.")


# Programa principal
MostrarRutas()
ruta = LeerEntero("Seleccione la ruta (1-3): ", 1, 3)
pasajeros = LeerEntero("Número de pasajeros: ", 1, 1000)

tarifa = ObtenerTarifa(ruta)
subtotal = tarifa * pasajeros
total = CalcularTotal(tarifa, pasajeros)
descuento = subtotal - total

MostrarBoleto(ruta, pasajeros, subtotal, descuento, total)
