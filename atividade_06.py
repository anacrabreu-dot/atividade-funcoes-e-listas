numeros = []
for i in range(5):
    numero = float(input("Digite um número: "))
    numeros.append(numero)
    soma = sum(numeros)
print(f"Sua lista é: {numeros}")
print(f"A soma de tudo é: {soma}")