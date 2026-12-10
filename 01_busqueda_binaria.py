# Algoritmo 1: Búsqueda binaria
def busqueda_binaria(lista, objetivo):
    inicio, fin = 0, len(lista) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1


if __name__ == "__main__":
    datos = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print("Índice de 23:", busqueda_binaria(datos, 23))
    print("Índice de 100:", busqueda_binaria(datos, 100))
