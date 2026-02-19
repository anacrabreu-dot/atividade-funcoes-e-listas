numeros = []
pares = []

def filtro(numeros):
    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)
    return pares
print("Digite 6 números")
for i in range(1, 7):
    numero = int(input(f"Digite o {i} numero: "))
    numeros.append(numero)
print(numeros)
print(f"Os números pares são: {filtro(numeros)}")