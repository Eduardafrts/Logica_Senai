# Obter salário
salario = float(input('Digite o seu salário: '))

# Obter porcentagem
divisao = salario / 100
porcentagem = divisao * 10

#Novo salario
novosa = salario + porcentagem
print(f'Seu novo salário é {novosa}, ele teve um aumento de {porcentagem} reais')

