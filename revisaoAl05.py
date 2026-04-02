a = float(input("numero 1: "))
b = float(input("numero 2: "))
op = input ("Operação (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)

else:
    print("Operação invalida")