# Algoritmo 10: Factorial recursivo y Torres de Hanoi
def factorial(n):
    if n < 0:
        raise ValueError("El factorial no está definido para negativos")
    return 1 if n <= 1 else n * factorial(n - 1)


def hanoi(n, origen, destino, auxiliar, movimientos):
    if n == 1:
        movimientos.append(f"Mover disco 1 de {origen} a {destino}")
        return
    hanoi(n - 1, origen, auxiliar, destino, movimientos)
    movimientos.append(f"Mover disco {n} de {origen} a {destino}")
    hanoi(n - 1, auxiliar, destino, origen, movimientos)


if __name__ == "__main__":
    print("5! =", factorial(5))
    pasos = []
    hanoi(3, "A", "C", "B", pasos)
    print(f"Hanoi con 3 discos ({len(pasos)} movimientos):")
    for p in pasos:
        print("  ", p)
