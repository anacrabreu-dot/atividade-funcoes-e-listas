notas = []

for i in range(5):
    nota = int(input("Digite uma nota: "))
    notas.append(nota)
media = sum(notas) / 5
print(media)