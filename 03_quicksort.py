# Algoritmo 3: Quicksort
def quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivote = lista[len(lista) // 2]
    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)


if __name__ == "__main__":
    print(quicksort([3, 6, 8, 10, 1, 2, 1]))
