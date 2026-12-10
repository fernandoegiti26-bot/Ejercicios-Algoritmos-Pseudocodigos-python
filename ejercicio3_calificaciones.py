# Ejercicio 3. Sistema de calculo de calificaciones

def MostrarBienvenida():
    print("===== SISTEMA DE CALIFICACIONES =====")


def CalcularPromedio(saber, saberHacer, ser):
    # Ponderaciones: 40 %, 50 % y 10 %
    return (saber * 40 + saberHacer * 50 + ser * 10) / 100


def DeterminarEstado(promedio):
    if promedio >= 70:
        return "Aprobado"
    else:
        return "No aprobado"


def MostrarResultado(nombre, saber, saberHacer, ser, promedio, estado):
    print("\n========== RESULTADO ==========")
    print("Estudiante:    ", nombre)
    print("Saber:         ", saber)
    print("Saber hacer:   ", saberHacer)
    print("Ser y convivir:", ser)
    print("Promedio final:", promedio)
    print("Estado:        ", estado)


def LeerCalificacion(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 100:
                return nota
        except ValueError:
            pass
        print("Escriba un número entre 0 y 100.")


# Programa principal
MostrarBienvenida()
nombre = input("Nombre del estudiante: ")
saber = LeerCalificacion("Calificación de Saber: ")
saberHacer = LeerCalificacion("Calificación de Saber hacer: ")
ser = LeerCalificacion("Calificación de Ser y convivir: ")

promedio = CalcularPromedio(saber, saberHacer, ser)
estado = DeterminarEstado(promedio)
MostrarResultado(nombre, saber, saberHacer, ser, promedio, estado)
