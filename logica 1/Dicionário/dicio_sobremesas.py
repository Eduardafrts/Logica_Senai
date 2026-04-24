from time import sleep
from colorama import Fore

sobremesas = []

# Introdução

sleep(0.5)
print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
sleep(0.5)
print('Seja bem vindo ao dicionário de sobremesas!')
sleep(0.5)
print('-------------------------------------------------------------------')
print()
sleep(0.5)

# Menu

while True :
    sleep(0.5)
    print(Fore.LIGHTYELLOW_EX + 'O que você deseja fazer?')
    sleep(0.5)
    print(Fore.LIGHTWHITE_EX + '[1] Adicionar sobremesa')
    sleep(0.5)
    print('[2] Listar todos')
    sleep(0.5)
    print('[3] Quantidade total')
    sleep(0.5)
    print('[4] Sair')
    sleep(0.5)
    print()
    opcao = input(Fore.LIGHTYELLOW_EX + 'Digite sua opção: ')
    sleep(0.5)
    print()
    
# Adicionar sobremesa
    if opcao == "1":
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Adicione!')
        print(Fore.LIGHTWHITE_EX + '')
        sleep(0.5)
        sobremesas1 = {}
        sobremesas1['nome'] = input('NOME: Digite o nome da sobremesa: ')
        sobremesas1['preco'] = input('PREÇO: Digite o preço da sobremesa: ')
        sobremesas1['textura'] = input('TEXTURA: Digite a textura da sobremesa: ')
        sobremesas1['origem'] = input('ORIGEM: Digite a origem da sobremesa: ')
        sobremesas.append(sobremesas1)
        
    if opcao == "2":
        # Listar tudo
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Lista completa!')
        print(Fore.LIGHTWHITE_EX + '')
        sleep(0.5)
        print()
        print("Lista")
        print()
        for sobremesa in sobremesas:
            for chave, valor in sobremesas1.items():
                print(f"{chave}: {valor}")
                print()
       
    if opcao == "3":
        sleep(0.5)
        print(Fore.LIGHTCYAN_EX + '-------------------------------------------------------------------')
        sleep(0.5)
        print('Quantidade de sobremesas')
        print(Fore.LIGHTWHITE_EX + '')
        sleep(0.5)
        print(f"Você possui {len(sobremesas)} sobremesas.")
        print()
        sleep(2)
       
    if opcao == "4":
        break
