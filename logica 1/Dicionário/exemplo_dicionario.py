# Criar um dicionário
#aluno = {
  #'nome':'Duda linda',
  #'idade':16,
  #'serie':'2° ano EM',
  #'altura': 1.60
#    }
# chave: valor
# Chave sempre entre aspas e minusculo

# Adicionar um campo/característica
aluno['genero'] = 'feminino'

# Exibir um dicionário
for chave,valor in aluno.items():
    print(f'{chave},{valor}')
    
# Exibir um item
print(aluno['nome'])

aluno = {
  'nome':'',
  'idade':18,
  'serie':'2° ano EM',
  'altura': 1.60
    }
