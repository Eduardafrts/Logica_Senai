# Atividade

# Etapa 1 - Criação de lista
objetos = ['Lápis', 'Caneta', 'Borracha', 'Apontador', 'Corretivo']
print(f'ETAPA 1 - LISTA CRIADA!')
print('OBJETOS PRESENTES NA LISTA:')
for objeto in objetos:
    print(objeto)
print('')

# Etapa 2 - Adicionar mais um objeto
obj = 'Tesoura'
objetos.append(obj)
print(f'ETAPA 2 - OBJETO {obj} ADICIONADO!')
print('')

# Etapa 3 - Acessar segundo objeto e exibir
print('ETAPA 3 - Segundo objeto:')
print(f'O segundo objeto é {objetos[1]}.')
print('')

# Etapa 4 - Remover e exibir objeto
tirado = objetos.pop()
print('ETAPA 4 - Objeto removido:')
print(f'O objeto removido é {tirado}.')
print('')

# Etapa 5 - Exibir tamanho da lista
print('ETAPA 5 - Tamanho da lista:')
print(f'O tamanho da lista é {len(objetos)}.')
print('')

# Etapa 6 - Mostrar todos os itens
print('ETAPA 6 - Todos os items:')
for objeto in objetos:
    print(objeto)
print('')

# Etapa 7 - Verificar cadeira, e adicionar ou remover
if 'Cadeira' in objetos:
    objetos.remove('Cadeira')
    print('ETAPA 7 - Cadeira removida da lista!')
else:
    objetos.append('Cadeira')
    print('ETAPA 7 - Cadeira adicionada a lista')
    
# Etapa 8 - Antes e depois da lista ordenada
print('')
print('ETAPA 8 - Lista desordenada')
for objeto in objetos:
    print(objeto)
print('')
print('ETAPA 8 - Lista ordenada')
objetos.sort()
for objeto in objetos:
    print(objeto)
print('')

# Etapa 9 - Exibir primeiro e último
print('ETAPA 9 - Primeiro e ultimo número')
print(f'O primeiro objeto é {objetos[0]}.')
print(f'O último objeto é {objetos[4]}.')

# Etapa 10 - Limpar lista
objetos.clear()
print('')
print('ETAPA 10 - Lista limpa!')
