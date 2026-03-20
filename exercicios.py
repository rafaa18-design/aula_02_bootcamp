# #### Inteiros (`int`)

# 1. Escreva um programa que soma dois números inteiros inseridos pelo usuário.
# n1 = int(input("Informe o 1º número: "))
# n2 = int(input("Informe o 2º número: "))
# soma = n1 + n2

# print(f"{n1} + {n2} = {soma}")


# 2. Crie um programa que receba um número do usuário e calcule o resto da divisão desse número por 5.
# n1 = int(input("Digite um numero: "))
# resto = n1 % 5

# print(f"resto de {n1} ÷ 5 = {resto}")


# 3. Desenvolva um programa que multiplique dois números fornecidos pelo usuário e mostre o resultado.
# n1 = int(input("Informe o 1º número: "))
# n2 = int(input("Informe o 2º número: "))
# multiplicacao = n1 * n2

# print(f"{n1} x {n2} = {multiplicacao}")


# 4. Faça um programa que peça dois números inteiros e imprima a divisão inteira do primeiro pelo segundo.
# n1 = int(input("Informe o 1º número: "))
# n2 = int(input("Informe o 2º número: "))
# divisao = n1 // n2

# print(f"{n1} ÷ {n2} = {divisao}")


# 5. Escreva um programa que calcule o quadrado de um número fornecido pelo usuário.
# n1 = int(input("Informe o número: "))
# quadrado_numero = n1**2

# print(f"quadrado de {n1} = {quadrado_numero}")

# #### Números de Ponto Flutuante (`float`)

# 6. Escreva um programa que receba dois números flutuantes e realize sua adição.
# n1 = float(input("Informe o número: "))
# n2 = float(input("Informe outro número: "))
# soma = n1 + n2

# print(f"{n1} + {n2} = {soma}")


# 7. Crie um programa que calcule a média de dois números flutuantes fornecidos pelo usuário.
# n1 = float(input("Informe o número: "))
# n2 = float(input("Informe outro número: "))
# media = (n1 + n2) / 2

# print(f"média de {n1} e {n2} = {media}")


# 8. Desenvolva um programa que calcule a potência de um número (base e expoente fornecidos pelo usuário).
# base = float(input("Informe a base da potecia: "))
# n_vezes = float(input("Informe o número da potência: "))

# potencia = base**n_vezes

# print(f"potencia de {base} por {n_vezes} = {potencia}")


# 9. Faça um programa que converta a temperatura de Celsius para Fahrenheit.
# celsius = float(input("informe a temperatua em Celsius: "))
# print(f"{celsius}ºC")

# conversao_fahrenheit = (celsius * 1.8) + 32

# print(f"{celsius}ºC para fahrenheit = {conversao_fahrenheit}ºF  ")


# 10. Escreva um programa que calcule a área de um círculo, recebendo o raio como entrada.
# raio = float(input("Informe o raio do círculo: "))
# import math
# area = math.pi * (raio**2)

# print(f"Área do círculo de raio {raio} = {round(area,2)} e/ou {area:.2f}")

# #### Strings (`str`)

# 11. Escreva um programa que receba uma string do usuário e a converta para maiúsculas.
# str = input("Escreva para torná-la maiúscula: ")
# print(str.upper())


# 12. Crie um programa que receba o nome completo do usuário e imprima o nome com todas as letras minúsculas.
# nome_completo = input("Informe nome completo: ")
# print(nome_completo.lower())


# 13. Desenvolva um programa que peça ao usuário para inserir uma frase e, em seguida, imprima esta frase sem espaços em branco no início e no final.
# frase = input("Escrava: ")
# print(frase.strip())


# 14. Faça um programa que peça ao usuário para digitar uma data no formato "dd/mm/aaaa" e, em seguida, imprima o dia, o mês e o ano separadamente.
# data = input("Informe uma data dd/mm/aaaa: ")
# print(data)
# print(data.split("/"))


# 15. Escreva um programa que concatene duas strings fornecidas pelo usuário.
# str1 = input("escreva: ")
# str2 = input("escreva de novo: ")

# print(str1 +" "+ str2)

# #### Booleanos (`bool`)

# 16. Escreva um programa que avalie duas expressões booleanas inseridas pelo usuário e retorne o resultado da operação AND entre elas.
# b1 = False
# b2 = True
# resultado = b1 and b2

# print(resultado)
# # 17. Crie um programa que receba dois valores booleanos do usuário e retorne o resultado da operação OR.
# b1 = False
# b2 = True
# resultado = b1 or b2

# print(resultado)


# 18. Desenvolva um programa que peça ao usuário para inserir um valor booleano e, em seguida, inverta esse valor.
# boolean = bool(input("Insira um valor bollean: "))
# print(not boolean)


# 19. Faça um programa que compare se dois números fornecidos pelo usuário são iguais.
# n1 = int(input("insira um numero: "))
# n2 = int(input("insira outro numero: "))

# if (n1 == n2):
#     print("Números iguais")
# else:
#     print("Números diferentes")    


# 20. Escreva um programa que verifique se dois números fornecidos pelo usuário são diferentes.
n1 = int(input("insira um numero: "))
n2 = int(input("insira outro numero: "))

if (n1 != n2):
    print("Números diferentes")
else:
    print("Números iguais")


# #### try-except e if

# 21: Conversor de Temperatura
# 22: Verificador de Palíndromo
# 23: Calculadora Simples
# 24: Classificador de Números
# 25: Conversão de Tipo com Validação