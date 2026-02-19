def media(lista):
    for i in range(1, 5):
        num = int(input(f"Digite {i} número: "))
        lista.append(num)
    return sum(lista) / len(lista)
lista = []
print(f"Sua média é: {media(lista)}")