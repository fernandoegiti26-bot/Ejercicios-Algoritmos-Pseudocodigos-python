# Algoritmo 5: Máximo común divisor (Euclides)
def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    print("MCD(48, 18) =", mcd(48, 18))
    print("MCD(101, 10) =", mcd(101, 10))
