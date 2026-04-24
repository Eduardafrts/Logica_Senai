# Loop infinito
# Break interrompe o loop
while True:
    print('Good morning!')
    break

# Loop que para com uma condição
opcao = '0'
while True:
    print('choose an option')
    print('[1] - Somar')
    print('[2] - Subtrair')
    print('[0] - Sair')
    opcao = input('Type the option: ')
    if opcao == '1':
        print('somei')
    elif opcao == '2':
        print('subtrai')
        
# Exemplo de contagem de 1 a 10
n = 0
while n <= 10:
    print(n)
    n = n + 1
    # n += 1 = incrementa
    # n -= 1 = decrementa



