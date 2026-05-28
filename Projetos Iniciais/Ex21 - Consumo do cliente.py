#Dados de Entrada: quantidade Hambúrguer, quantidade Cheeseburger, quantidade Fritas, quantidade Refrigerante, quantidade Milkshake

quantidade_hamburguer = int(input("Digite a quantidade de Hambúrguer: "))
quantidade_cheeseburger = int(input("Digite a quantidade de Cheeseburger: "))
quantidade_fritas = int(input("Digite a quantidade de Fritas: "))
quantidade_refrigerante = int(input("Digite a quantidade de Refrigerante: "))
quantidade_milkshake = int(input("Digite a quantidade de Milkshake: "))

#Consumo Por Produto

total_hamburquer = quantidade_hamburguer * 15
total_cheeseburguer = quantidade_cheeseburger * 12.50
total_fritas = quantidade_fritas * 9.5
total_refrigerante = quantidade_refrigerante * 7
total_milkshake = quantidade_milkshake * 10

#Consumo Total

consumo_total = total_fritas + total_cheeseburguer + total_hamburquer + total_milkshake + total_refrigerante 

#Processamento
print("==========TOTAL DO PEDIDO==========")
print(f"Hambúrguer: R$ {total_hamburquer:.2f}")
print(f"Cheseburguer: R$ {total_cheeseburguer:.2f}")
print(f"Fritas: R$ {total_fritas:.2f}")
print(f"Refrigerante: R$ {total_refrigerante:.2f}")
print(f"Milkshake: R$ {total_milkshake:.2f}")
print(f"Consumo total: R$ {consumo_total:.2f}")