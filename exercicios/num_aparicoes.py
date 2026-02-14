lista = [1,2,3,3,2,1,1,1,1,1,5,6,7,7,6,5]

numero = input("Entre com um numero:")
numero = int(numero)

contador = 0
for i in lista:
    if i == numero:
        contador += 1

print("quantidade é:", contador)