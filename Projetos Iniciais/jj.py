#dia da semana com Match

dia = int(input("Dia da semana: "))

match dia:
    case 0:
        print("Domingo")
    case 1:
        print("Segunda")
    case 2:
        print("Terça")
    case 3:
        print("Quarta")
    case 4:
        print("Quinta")
    case 5:
        print("Sexta")
    case 6:
        print("Sábado")
    case _:
        print("Inválido")
