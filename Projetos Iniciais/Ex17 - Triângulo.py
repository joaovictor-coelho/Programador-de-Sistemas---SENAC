# Como descobrir qual triângulo é formado por 3 lados?

l_a = int(input("Informe o valor do Lado A: "))
l_b = int(input("Informe o valor do Lado B: "))
l_c = int(input("Informe o valor do Lado C: "))

if l_a <= 0 or l_b <= 0 or l_c <= 0:
    print("Os lados devem ser valores positivos.")
elif l_a + l_b <= l_c or l_a + l_c <= l_b or l_b + l_c <= l_a:
    print("Os valores informados não formam um triângulo.")
elif l_a == l_b == l_c:
    print("Triângulo Equilátero")
elif l_a == l_b or l_a == l_c or l_b == l_c:
    print("Triângulo Isósceles")
else:
    print("Triângulo Escaleno")