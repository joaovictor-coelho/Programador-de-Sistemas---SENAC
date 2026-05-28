#Dados de Entrada: valor, código
print()
print("====================================")
print()
print("===== Conferência de Produtos ======")
print("=                                  =")
print("=        Código === Aumento        =")
print("=             1 --- 15%            =")
print("=             3 --- 20%            =")
print("=             5 --- 25%            =")
print("=             7 --- 30%            =")
print("=                                  =")
print()
valor = float(input("Digite o valor do produto: R$ "))
codigo = int(input("Digite o código do produto: "))
print()
print("=                                  =")
print()
match codigo:
    case 1:
        novo_valor = valor * 1.15

    case 3:
        novo_valor = valor * 1.20

    case 5:
        novo_valor = valor * 1.25

    case 7:
        novo_valor = valor * 1.30

    case _:
        print("Código inválido!")
        novo_valor = valor

print("O valor do produto atualizado é: R$", novo_valor)