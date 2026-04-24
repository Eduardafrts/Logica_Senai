import time
from colorama import Fore
notas = []
abaixo = 0
acima = 0

print(Fore.LIGHTCYAN_EX + 'Sejam bem vindos ao programa de gerenciação de notas!')
time.sleep(1)
# Menu
opcao = ''
while opcao != '0':
    print()
    print(Fore.LIGHTBLUE_EX + 'Escolha uma opção!')
    time.sleep(1)
    print('')
    print(Fore.WHITE + '[1] - Cadastrar nota')
    time.sleep(0.5)
    print('[2] - Notas em ordem crescente')
    time.sleep(0.5)
    print('[3] - Ver quantidade de notas')
    time.sleep(0.5)
    print('[4] - Ver média das notas')
    time.sleep(0.5)
    print('[5] - Ver maior e menor nota')
    time.sleep(0.5)
    print('[0] - Sair')
    time.sleep(0.5)
    opcao = input(Fore.LIGHTBLUE_EX + 'Digite a opção: ')
    print('')
    try:
        if opcao != '1' and opcao != '2' and opcao != '3' and opcao != '4' and opcao != '5':
            raise Exception
    except Exception:
        print('ERRO! Digite: 1, 2, 3, 4 ou 5. Sem caractéres adicionais')
    # Opção é 1
    if opcao == '1':
        while True:
            time.sleep(0.5)
            print(Fore.LIGHTYELLOW_EX + 'Cadastro de nota:')
            time.sleep(0.5)
            nota = float(input(Fore.WHITE + 'Digite uma nota entre 0 e 100: '))
            try:
                if nota < 0 or nota > 100:
                    raise Exception
            except ValueError:
                print('Digite apenas números')
            except Exception:
                print('A nota deve ser maior que 0 e menor que 100!')
            notas.append(nota)
    elif opcao == '2':
        notas.sort()
        time.sleep(0.5)
        print(Fore.LIGHTYELLOW_EX + 'Notas em ordem crescente:')
        time.sleep(0.3)
        print(Fore.WHITE + 'As notas em ordem crescentes ficam:')
        for notinha in notas:
            print(notinha)
    elif opcao == '3':
        while True:
            time.sleep(0.5)
            print(Fore.LIGHTYELLOW_EX + 'Quantidade de notas:')
            time.sleep(0.3)
            print(Fore.WHITE + 'Escolha uma opção: ')
            time.sleep(0.5)
            print('[6] - Notas abaixo da média')
            time.sleep(0.5)
            print('[7] - Notas acima da média')
            time.sleep(0.5)
            print('[8] - Total')
            time.sleep(0.5)
            print('[9] - Voltar')
            time.sleep(0.5)
            media = sum(notas)/len(notas)
            escolha = input('Digite a opção: ')
            print()
            if escolha == '6':
                media = sum(notas)/len(notas)
                for notinha in notas:
                    if notinha <= media:
                        abaixo += 1
                        print(f'Há {abaixo} nota(s) abaixo da média')
                        print()
                    else:
                        acima += 1
            elif escolha == '7':
                print(f'Há {acima} nota(s) acima da média')
                print()
            elif escolha == '8':
                print(f'Há {len(notas)} nota(s) no total')
                print()
            elif escolha == '9':
                break
    elif opcao == '4':
        time.sleep(0.5)
        print(Fore.LIGHTYELLOW_EX + 'Média das Notas:')
        media = sum(notas)/len(notas)
        time.sleep(0.5)
        print(Fore.WHITE + f'A média das notas é {media}')
        time.sleep(0.5)
        print('')
    elif opcao == '5':
        while True:
            print(Fore.LIGHTYELLOW_EX + 'Maior e menor nota')
            time.sleep(0.5)
            print(Fore.WHITE + 'O que você deseja ver?')
            time.sleep(0.5)
            print('[10] - Maior nota')
            time.sleep(0.5)
            print('[11] - Menor nota')
            time.sleep(0.5)
            print('[12] - Ambas')
            time.sleep(0.5)
            print('[13] - Voltar')
            time.sleep(0.5)
            choosen = input(Fore.LIGHTBLUE_EX + 'Digite a opção: ')
            print('')
            if choosen == '10':
                print(Fore.WHITE + f'A maior nota é {max(notas)}')
                print('')
            elif choosen == '11':
                print(f'A menor nota é {min(notas)}')
                print('')
            elif choosen == '12':
                print(f'A maior nota é {max(notas)} e a menor é {min(notas)}')
                print('')
            elif choosen == '13':
                break
    elif opcao == '0':
        break
    
