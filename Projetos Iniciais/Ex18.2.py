qtd_carros_vendidos = int(input("Digite a quantidade de carros vendidos: "))
valor_total_vendas = float(input("Digite o valor total em vendas:R$ "))
salario_fixo = float(input("Digite o valor do salário fixo:R$ "))
comissao_por_carro = float(input("Digite o valor da comissão por carro vendido:R$ "))

comissao_vendas = comissao_por_carro * qtd_carros_vendidos
comissao_vendas_fixo = valor_total_vendas * 0.05

salario_final = salario_fixo + comissao_vendas + comissao_vendas_fixo

print(f"O salário final é: R$ {salario_final}")