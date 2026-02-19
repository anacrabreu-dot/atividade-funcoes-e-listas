numeros = []

for i in range(5):
    num = int(input("Digite um número: "))
    numeros.append(num)
    maior = max(numeros)
print(numeros)
print(f"O maior número é: {maior}")