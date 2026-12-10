# Algoritmo 2: Ordenamiento burbuja
def burbuja(lista):
    a = lista[:]
    n = len(a)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                intercambio = True
        if not intercambio:
            break
    return a


if __name__ == "__main__":
    print(burbuja([64, 34, 25, 12, 22, 11, 90]))
