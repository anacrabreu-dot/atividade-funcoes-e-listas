def quantidade(lista):
    return f"quantidade de itens na lista é igual a:{len(lista)}"
lista = []

while True:
    numero = int(input('Digite um número: '))
    if numero == 0:
        break
    else:
        lista.append(numero)
print(quantidade(lista))
    