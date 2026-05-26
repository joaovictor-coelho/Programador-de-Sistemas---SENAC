# Entrada 
conta = float(input("Digite o valor da conta: R$ ")) 
porcentagem = float(input("Digite a porcentagem da taxa de serviço: "))  
# Processamento 
taxa = conta * porcentagem / 100 
total = conta + taxa  
# Saída 
print("\n===== CONTA DO RESTAURANTE =====") 
print("Valor da conta: R$", conta) 
print("Taxa de serviço (" + str(porcentagem) + "%): R$", taxa) 
print("Total a pagar: R$", total)