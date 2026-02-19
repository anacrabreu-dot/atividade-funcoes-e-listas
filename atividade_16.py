def maior_valor(lista):
    return max(lista)

lista = [16, 89, 24, 38, 728, 990]
result = maior_valor(lista)
print(lista)
print(f'O maior número da sua lista é: {result}')

#outro jeito

def maior_valor_manualmente(lista):
    maior = lista[0]
    for numero in lista:
        if numero > maior:
            maior = numero
    return maior
print(f'O maior número da lista é: {maior_valor_manualmente(lista)}')