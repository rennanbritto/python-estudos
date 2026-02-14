soma = 0
qtd_entradas = 4

for i in range(qtd_entradas):
    altura = input("Entre com a altura:")
    altura = float(altura)
    soma+= altura

print("Soma das alturas:", soma)