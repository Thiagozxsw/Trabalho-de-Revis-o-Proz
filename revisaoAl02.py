n1 = float(input("nota 1: "))
n2 = float(input("nota 2: "))
n3 = float(input("nota 3: "))

media = (n1 + n2 + n3) / 3

print("Media:" , media)

if  media < 6:
    print("reprovado")
else:
    print("aprovado")