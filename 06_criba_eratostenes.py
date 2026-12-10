# Algoritmo 6: Criba de Eratóstenes
def criba_eratostenes(n):
    if n < 2:
        return []
    es_primo = [True] * (n + 1)
    es_primo[0] = es_primo[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if es_primo[i]:
            for j in range(i * i, n + 1, i):
                es_primo[j] = False
    return [i for i, primo in enumerate(es_primo) if primo]


if __name__ == "__main__":
    print("Primos hasta 50:", criba_eratostenes(50))
