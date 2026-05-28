print("========================")
print("===== Calculadora ======")
print("=                      =")
print("=   Digite a operação  =")
print("= 1 - SOMA             =")
print("= 2 - SUBTRAÇÃO        =")
print("= 3 - MULTIPLICAÇÃO    =")
print("= 4 - DIVISÃO          =")
print("=                      =")
operacao = int(input("= >>>>>> "))
print()
print("========================")
print()
n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

match operacao:
        case 1:
            result = n1 + n2
            print("O resultado é: ",result)
        case 2:
            result = n1 - n2   
            print("O resultado é: ",result)  
        case 3:
            result = n1 * n2     
            print("O resultado é: ",result)
        case 4:
            result = n1 / n2     
            print("O resultado é: ",result)
        case _:
            print("Operação inválida!")
print()
print("========================")