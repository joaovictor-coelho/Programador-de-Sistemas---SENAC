dia = int(input("Dia da semana: "))
print()
if (dia <0 or dia >7):
    print("Inválido, digite um número entre 0 e 7!")
elif dia == 1:
    print("Domingo")
elif dia == 2:
    print("Segunda-feira")
elif dia == 3:
    print("Terça-feira")
elif dia == 4:
    print("Quarta-feira")
elif dia == 5:
    print("Quinta-feira")
elif dia == 6:
    print("Sexta-feira")
elif dia == 7:
    print("Sábado")
else:
    print("Número inválido. Por favor, insira um número entre 1 e 7.")
print()