#Somente interessa a parte verdadeira
#Reajuste para quem ganha abaixo de 2.000 ganha 200 de reajuste
#if sem else

salario = float(input("Digite seu salário: "))

# Verificar salário
if salario <= 2000:
    salario = salario + 200

print(f"Seu salário é: R${salario}")