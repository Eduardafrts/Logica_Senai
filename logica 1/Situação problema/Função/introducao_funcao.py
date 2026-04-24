# Como criar uma função
# Estrutura
# def nome():

def exibir_saudacao():
    print('Good morning')
    
# exibir_saudacao()

def solicitar_nome():
    nome = input('Type your name: ')
    return nome

#print(solicitar_nome())

# Usar o return quando precisar utilizar aquela informação
def somar():
    num1 = float(input('Type a number: '))
    num2 = float(input('Type another number: '))
    resultado = num1 + num2
    return resultado

# print(somar())

# Não preciso do return quando é só para exibir
def exibir_soma():
    num1 = float(input('Type a number: '))
    num2 = float(input('Type another number: '))
    resultado = num1 + num2
    print(f'{resultado}')

# Usamos parâmetros para informar valores externos
# Usamos a virgula para separar os parâmetros
def somar(num1, num2):
    resultado = num1 + num2
    return resultado

print (somar(5, 5))