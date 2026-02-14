#user digita frases até enter. Retorna a quantidade de vezes de ele digitou cada frase

dados = {}

while True:
    frase = input("Entre com a frase:\n")
    if frase == "": #enter, string vazia
        break

    if frase not in dados:
        dados[frase] = 1
    else:
        dados[frase] += 1


for i in dados:
    print(i, "=", dados[i])