lista_frutas = ["maçã", 'banana', 'uva', 'manga', 'abacate', 'amora']
print(f"Sua lista é: {lista_frutas}, escolha uma fruta a ser removida")
print("-----")
resposta = input("Digite a fruta a ser removida: ")
lista_frutas.remove(resposta)
print(f"A fruta removida foi: {resposta}")
print(lista_frutas)
