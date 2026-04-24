# Calculadora de depesas
valor_total = 0
qntdade = 0
opcao = 0
while opcao != '0':
    print('Opções: ')
    print('[0] - Sair')
    print('[1] - Adicionar valor da despesa')
    print('[2] - Mostrar a quantidade de despesas e o valor total')
    print('[3] - Dividir com mais pessoas')
    opcao = input('Digite uma opção: ')
    if opcao == '1':
        valor = float(input('Digite o valor da despesa: '))
        valor_total = valor_total + valor
        qntdade = qntdade + 1
        print('Valor adicionado')
    elif opcao == '2':
        print(f'A quantidade de despesas é {qntdade} e o valor total é {valor_total}')
    elif opcao == '3':
        pessoas = int(input('Com quantas pessoas você deseja dividir? '))
        divisao = valor_total / pessoas
        print(f'Cada pessoa pagará {divisao}')
    else:
        break
        
    
        