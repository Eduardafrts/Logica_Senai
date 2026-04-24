# Obter ano de nascimento

nascimento = int(input('Em que ano você nasceu? '))
ano_atual = int(input('Qual o ano atual? '))

idade = ano_atual - nascimento
maioridade = 18

if idade >= maioridade:
    print('Você é de maior')
else:
    print('Você é de menor')
