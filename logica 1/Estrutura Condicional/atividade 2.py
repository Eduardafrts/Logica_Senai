# Obter notas
nota1 = float(input('Digite a primeira nota (de 0 a 100): '))
nota2 = float(input('Digite a segunda nota (de 0 a 100): '))

soma = nota1 + nota2
media = soma / 2

determinante = 70

if media >= determinante:
    print('Você foi aprovado!')
else:
    print('Você foi reprovado, melhore!')
