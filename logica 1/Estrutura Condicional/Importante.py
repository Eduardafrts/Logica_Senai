# Como salvar dados/informações
# Usando variável:
nome = "duda"
salario = 1500.50


# Como solicitar informações
# Usando input
nome = input('Digite o seu nome: ')
salario = float(input('Digite seu salario: '))

# Como exibir informações
# Usando o print
print(f'Seu nome é {nome} e seu salário é {salario}')

# Como fazer verificações
# Usando if else e elif
if salario > 1600:
    print('Salário maior que o minímo')
else:
    print('Salário menor que o minímo')
    
# Como solicitar informações complexas
# Fazendo um menu
print('Escolha seu sexo')
print('1 - Masculino')
print('2- Feminino')
sexo_escolha = input('Digite a opção: ')

if sexo_escolha == '1':
    sexo = 'Masculino'
elif sexo_escolha == '2':
    sexo = 'Feminino'
else:
    print('Opção invalída')