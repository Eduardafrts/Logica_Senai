# Jogo par ou ímpar
import random
import time
num_aleatorio = random.randint(0, 5)

while True:
    print('Seja bem vindos ao jogo Par ou Ímpar!')
    time.sleep(1.0)
    print()
    print('Escolha entre par ou impar e um número. Logo veremos quem ganhará!')
    print('Digite [A] para jogar!')
    print('Digite [B] para sair')
    jogo = input('Quer jogar?: ')
    time.sleep(1.0)
    print()
    if jogo == 'A':
        print('Escolha:')
        print('Digite [P] para par!')
        print('Digite [I] para impar!')
        escolha = input('Digite sua escolha: ')
        seu_num = int(input('Agora escolha um número de 1 a 5: '))
        soma = num_aleatorio % seu_num
        if soma == 0 and escolha == 'P':
            print(f'Parabéns! Você ganhou!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma >= 0 and escolha == 'P':
            print(f'Você perdeu!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma == 0 and escolha == 'I':
            print(f'Parabéns! Você ganhou!O número escolhido pela máquina era {num_aleatorio}')
            print()
        elif soma >= 0 and escolha == 'I':
            print(f'Parabéns! Você ganhou.O número escolhido pela máquina era {num_aleatorio}')
            print()
    elif jogo == 'B':
        break


