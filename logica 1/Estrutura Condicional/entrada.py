nascimento = int(input('Em que ano você nasceu? '))
estudante = input('Você é estudante, sim ou não? ')
idade = 2026 - nascimento

if idade >= 60 or estudante == 'sim':
    print('Paga meia entrada')
else:
    print('Paga inteira')
