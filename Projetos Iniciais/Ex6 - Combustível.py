#Entrada

tempo_gasto = float(input("Digite o tempo gasto: "))
velocidade_media = float(input("Digite a Velocidade Média: "))

#Processamento 

distancia = tempo_gasto * velocidade_media
consumo = 12  # Km/L
combustivel_gasto = distancia/12

#Saída

print(f"A distância é: {distancia:.2f} Km e a  quantidade de combustível é: {combustivel_gasto:.2f} litros")