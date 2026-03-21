### Desafio - Refatorar o projeto da aula anterior evitando Bugs!

# 1) Solicita ao usuário que digite seu nome

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante

# 4) Calcule o valor do bônus final

# 5) Imprime a mensagem personalizada incluindo o nome do usuário, salário e bônus

# Bônus: Quantos bugs e riscos você consegue identificar nesse programa?
CONSTANTE_BONUS = 1000

nome = input("Informe seu nome: ")
if (nome.isdigit()):
        print("Nome escrito errado!")
        exit()
elif (len(nome) == 0):
        print("Nome não pode ficar vazio")
        exit()
elif (nome.isspace()):
        nome = print("Informe seu nome!! ")
        exit()

try:
    salario = float(input("Informe seu salário: "))
except ValueError:
    print("Formato inválido de salário")
    exit()

try:                  
    bonus = float(input("Informe o valor do bônus: "))
except ValueError:
    print("Formato inválido de bônus")
    exit()           


valor_bonus = (salario * bonus)-salario
kpi = (valor_bonus + salario)/CONSTANTE_BONUS

print(f"Olá {nome} seu salário é de {salario:,.2f}$, ganhou um bônus de {valor_bonus:,.1f}$ e seu KPI é de {kpi:.1f}")
