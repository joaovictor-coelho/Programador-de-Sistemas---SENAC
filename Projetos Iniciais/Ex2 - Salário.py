#Entrada

salario  = float(input("Digite seu salário atual: "))
reajuste = float(input("Digite o percentual de reajuste: "))

#Processamento

valor_reajuste = (salario * reajuste) / 100
novo_salario = salario + valor_reajuste

#Saída

print("\n===== REAJUSTE SALARIAL =====")
print(f"O novo salário é R$ {novo_salario:.2f}")