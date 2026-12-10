# Algoritmo 8: Conversión de decimal a binario
def decimal_a_binario(n):
    if n == 0:
        return "0"
    binario = ""
    while n > 0:
        binario = str(n % 2) + binario
        n //= 2
    return binario


if __name__ == "__main__":
    for numero in (5, 10, 255):
        print(f"{numero} -> {decimal_a_binario(numero)}")
