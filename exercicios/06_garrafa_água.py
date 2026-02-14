natural = 1.50
gas = 2.50

pedido = input("Qual o tipo de água:\n natural \n com gás\n")

print("Total a pagar é:")
if pedido == "natural":
    print(natural)
elif pedido in ("com gás", "com gas", "gas"):
    print(gas)
else:
    print("pedido não reconhecido pelo sistema.")
