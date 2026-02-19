def definir_pares(numero):
    if numero % 2 == 0:
        return "É um número par!"
    else:
        return "É um numero ímpar"

numero = int(input("Digite um número: "))
print(definir_pares(numero))
        