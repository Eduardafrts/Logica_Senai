# Solicitar dados
from funcoes import calcular_idade_try
sexo = input('Seu sexo é feminino ou masculino? ')
idade = calcular_idade_try()

if sexo == 'feminino' and idade >= 62:
    print('Pode se aposentar')
elif sexo == 'masculino' and idade >= 65:
    print('Pode se aposentar')
else:
    print('Não pode se aposentar')