# Solicitação
produto = str(input('Digite o nome do produto: '))
preco = float(input('Digite o preço do produto: '))

# Porcentagem
divisao = preco / 100
porcentagem = divisao * 5

novovalor = preco - porcentagem

print(f'O valor do {produto} é {novovalor}, houve um desconto de {porcentagem} reais')
