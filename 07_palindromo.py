# Algoritmo 7: Verificar palíndromo
def es_palindromo(texto):
    limpio = "".join(c.lower() for c in texto if c.isalnum())
    return limpio == limpio[::-1]


if __name__ == "__main__":
    print("'Anita lava la tina':", es_palindromo("Anita lava la tina"))
    print("'Python':", es_palindromo("Python"))
