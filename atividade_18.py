def verificar_notas(notas):
    for i in range(1, 6):
        num = int(input(f"Digite {i}º nota: "))
        print(f'Nota {i}: {num}')
        notas.append(num)
        media = sum(notas) / 5
    return media
notas = []
print(f"Sua média é: {verificar_notas(notas)}")