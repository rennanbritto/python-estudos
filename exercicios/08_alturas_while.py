#recebe 4 alturas usando um laço e entrega a soma delas

soma = 0
qtd = 4

while qtd > 0:
    altura = input("Entre com a altura:\n ")
    altura = float (altura) #como recebeu uma string ali em cima, converte para um float
    soma += altura
    qtd -= 1

print("soma das alturas:", soma, "m")