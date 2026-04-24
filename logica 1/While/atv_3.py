# Menu de calculos
import math
opcao = 0

        
while opcao != '0':
    print('Opções')
    print('[0] - Sair')
    print('[1] - Raiz quadrada')
    print('[2] - Quadrado')
    print('[3] - Cubo')
    print('[4] - Tabuada')
    opcao = input('Digite a opção: ')
    print()
    print()
    if opcao == '1':
        numero = int(input('Digite seu número: '))
        raiz = math.sqrt(numero)
        print(f'A raiz quadrada do número é {raiz}.')
        print()
        print()
    elif opcao == '2':
        numero = int(input('Digite seu número: '))
        quadrado = numero * numero
        print(f'O {numero} ao quadrado é {quadrado}.')
        print()
        print()
    elif opcao == '3':
        
        numero = int(input('Digite seu número: '))
        cubo = numero * numero * numero
        print(f'O {numero} ao cubo é {cubo}.')
        print()
        print()
    elif opcao == '4':
        numero = int(input('Digite seu número: '))
        por1 = numero * 1
        por2 = numero * 2
        por3 = numero * 3
        por4 = numero * 4
        por5 = numero * 5
        por6 = numero * 6
        por7 = numero * 7
        por8 = numero * 8
        por9 = numero * 9
        por10 = numero * 10
        print(f'A sequência de números na tabuada do {numero} é {por1}, {por2}, {por3}, {por4}, {por5}, {por6}, {por7}, {por8}, {por9}, {por10}.')
        print()
        print()
        
        
        
    