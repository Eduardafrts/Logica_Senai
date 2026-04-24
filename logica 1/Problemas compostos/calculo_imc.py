# Calculo de IMC

def calculo_imc():
    peso = float(input('Qual é o seu peso? '))
    altura = float(input('Qual é sua altura? '))
    imc = peso / (altura * altura)
    if imc <= 18.5:
        print('Você está em estado de magreza')
    elif imc > 18.5 and imc <= 24.9:
        print('Você está em estado normal')
    elif imc >= 25 and imc <= 29.9:
        print('Você está em estado de sobrepeso')
    elif imc >= 30:
        print('Você está em estado de obesidade')
    return imc

calculo_imc()