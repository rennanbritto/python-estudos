# Recebe vários saldos do user e quando ele não dá nenhum input, apenas enter, exibimos a soma

saldo_total = 0

while True:
    saldo = input("Entre com o saldo: ")

    if saldo == "": #o enter equivale a uma string vazia
        break

    saldo_total += float(saldo)

print("saldo total:", saldo_total)