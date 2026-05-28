#O sistema deve permitir que o usuário informe o código da peça, quantidade de peças e valor unitário da peça

codigo_da_peca = int(input("Digite o código da peça: "))
qtd_pecas = int(input("Digite a quantidade de peças: "))
valor_unitario = float(input("Digite o valor unitário da peça:R$ "))

totalpecas = qtd_pecas*valor_unitario

print(f"Código da peça: {codigo_da_peca}")
print(f"Valor da peça: {valor_unitario}")
print(f"Quantidade de peças: {qtd_pecas}")
print(f"Valor total das peças:{totalpecas:.2f}")
