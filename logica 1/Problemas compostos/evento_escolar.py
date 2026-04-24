# Evento escolar
from time import sleep
from colorama import Fore
participantes = []

sleep(0.5)
print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
sleep(0.5)
print('Seja bem vindo ao programa de inscrição para o nosso evento escolar')
sleep(0.5)
print('-------------------------------------------------------------------')
print()
sleep(0.5)

while True :
    sleep(0.5)
    print(Fore.LIGHTYELLOW_EX + 'O que você deseja fazer?')
    sleep(0.5)
    print(Fore.LIGHTWHITE_EX + '[1] Cadastrar participantes')
    sleep(0.5)
    print('[2] Exibir o total de inscritos')
    sleep(0.5)
    print('[3] Exibir a lista de ordem alfabética')
    sleep(0.5)
    print('[4] Consulta de nome')
    sleep(0.5)
    print('[5] Sair')
    sleep(0.5)
    print()
    opcao = input(Fore.LIGHTYELLOW_EX + 'Digite sua opção: ')
    sleep(0.5)
    print()
    
# Cadastro de participantes:
    if opcao == '1':
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Cadastre os participantes!')
        sleep(0.5)
        print(Fore.LIGHTWHITE_EX + '[2] Para sair')
        sleep(0.5)
        print()
        while True:
            participante = input(Fore.LIGHTWHITE_EX + 'Digite o nome do participante: ')
            sleep(0.5)
            if participante in participantes:
                print(Fore.LIGHTBLUE_EX + 'Esse participante já está na lista')
                sleep(0.5)
            elif:
                participantes.append(participante)
                print(Fore.LIGHTBLUE_EX + 'Participante adicionado!')
                sleep(0.5)
            if participante == '2':
                participantes.remove('2')
                print()
                break
# Total de inscritos:
    if opcao == '2':
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Quantidade de participantes presentes na lista:')
        sleep(0.5)
        print(Fore.LIGHTWHITE_EX + f'Há {len(participantes)} participantes na lista.')
        sleep(0.5)
        print('')
# Lista em ordem alfabética
    if opcao == '3':
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Participantes presentes na lista:')
        sleep(0.5)
        participantes.sort()
        for participante in participantes:
            print(Fore.LIGHTWHITE_EX + participante)
            print('')
            sleep(0.5)
# Consulta de nome:
    if opcao == '4':
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Consulta de nome:')
        sleep(0.5)
        nome = input(Fore.LIGHTWHITE_EX + 'Digite o nome que deseja verificar: ')
        sleep(0.5)
        if nome in participantes:
            print(Fore.LIGHTBLUE_EX + 'Pessoa encontrada. Deseja remove-la?')
            sleep(0.5)
            print(Fore.LIGHTWHITE_EX + '[S] Sim')
            sleep(0.5)
            print(Fore.LIGHTWHITE_EX + '[N] Não')
            sleep(0.5)
            escolha = input(Fore.LIGHTWHITE_EX + 'Digite se deseja ou não: ')
            sleep(0.5)
            if escolha == 'S':
                participantes.remove(nome)
                print(Fore.LIGHTBLUE_EX + 'Participante removido')
                sleep(0.5)
            elif escolha == 'N':
                print(Fore.LIGHTBLUE_EX + 'Ok!')
                sleep(0.5)
        else:
            print(Fore.LIGHTBLUE_EX + 'Pessoa não encontrada. Deseja adiciona-la?')
            sleep(0.5)
            print(Fore.LIGHTWHITE_EX + '[S] Sim')
            sleep(0.5)
            print(Fore.LIGHTWHITE_EX + '[N] Não')
            sleep(0.5)
            decisao = input(Fore.LIGHTWHITE_EX + 'Digite se deseja ou não: ')
            sleep(0.5)
            if decisao == 'S':
                participantes.append(nome)
                print(Fore.LIGHTBLUE_EX + 'Participante adicionado')
                sleep(0.5)
            elif escolha == 'N':
                print(Fore.LIGHTBLUE_EX + 'Ok!')
                sleep(0.5)
# Sair
    if opcao == '5':
        break
