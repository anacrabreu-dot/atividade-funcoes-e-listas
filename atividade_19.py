def lista_compras(lista):
    adicionar = input("Adicione à lista de compras: ")
    lista.append(adicionar)
    remover = input("Tire um item da lista: ")
    if remover in lista:
        lista.remove(remover)
    else:
        print("Item não exixtente na lista.")
    return lista
lista = ['ovo', 'laranja', 'leite', 'macarrão', 'banana']
print(lista)
print(f'A lista atual é: {lista_compras(lista)}')
