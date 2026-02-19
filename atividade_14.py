def numero_valido(numero):
    if numero >= 0:
        print('É um número válido')
        return True
    else:
        print("Não é um número válido")
        return False
while True:
    try:
        numero = int(input("Digite um número: "))
        
        if numero_valido(numero):
            break
    except:
        print('Digite um número inteiro')