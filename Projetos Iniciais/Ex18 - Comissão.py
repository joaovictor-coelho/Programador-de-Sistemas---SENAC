#quantidade carros vendidos, valor total vendas, salário fixo, valor por carro vendido

qtd_carros_vendidos = int(input("Digite a quantidade de carros vendidos: "))
valor_total_vendas = float(input("Digite o valor total em vendas:R$ "))
salario_fixo = float(input("Digite o valor do Salário fixo:R$ "))

comissao_vendas_fixo = valor_total_vendas * 0.05
salario_final = salario_fixo + comissao_vendas_fixo

print(f"O salário final é: {salario_final}")