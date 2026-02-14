number = input("digite um número inteiro:\n")
number = int(number)

raiz = number ** (1/2) #raiz eh a mesma coisa que elevado a meio
raiz = round (raiz, 4) #arredonda para 4 dígitos pós vírgula
print("a raiz de ", number, "é:", raiz)