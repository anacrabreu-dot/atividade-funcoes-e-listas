def menu(lista):
    while True:
        resposta = int(input("Digite um número para o menu\n 1-Adicionar numeros e mostrar lista, \n 2-Calcular média e dar um sorriso, \n 3-Sair): "))
        print('-----')
        if resposta == 1:
            while True:
                numero = int(input("Digite um número(0 para parar): "))
                if numero == 0:
                    break 
                lista.append(numero) 
                print(lista)
                media = sum(lista) / len(lista)
            print(f'sua média é: {media:.2f}')                    
            print("-----")
        elif resposta == 2:
            if len(lista) > 0:
                media = sum(lista) / len(lista)
                print(f'sua média é: {media:.2f}') 
                print(":)")
            else:
                print("Divisão por zero")     
            print('-----')
        elif resposta == 3:
            print("Você escolheu sair")
            break
        else:
            print("Valor inválido")
        
lista = []
print(menu(lista))