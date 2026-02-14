natural = 1.50
gas = 2.50

pedido = input("Qual o tipo de água:\n natural \n com gás\n")
quantidade = input("Qual a quantidade de garrafas?\n")

quantidade = int(quantidade)

print("Total a pagar é:")
if pedido == "natural":
    print(natural * quantidade)

elif pedido in ("com gás", "com gas", "gas"):
    print(gas * quantidade)

else:
    print("pedido não reconhecido pelo sistema.")
