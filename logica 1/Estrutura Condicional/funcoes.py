def calcular_idade():
    nascimento = int(input('Em que ano você nasceu? '))
    idade = datetime.now().year - nascimento
    return idade

# Para importar funções externas
# Precisamos usar o import
# from arquivo import nome_das_funcoes

from datetime import datetime
print(datetime.now())
print(datetime.now().year)

def calcular_idade_try():
    while True:
        try:
            ano_atual = datetime.now().year
            nascimento = int(input('Em que ano você nasceu? '))
            
            if nascimento > ano_atual:
                raise Exception
            else:
                idade = datetime.now().year - nascimento
                return idade
        except ValueError:
                print('Digite apenas números. Ex.:1923')
        except Exception:
                print('Digite um ano menor que o atual.')
                
