# construa um programa que realiza o sorteio de um numero entre 1 e 5
# o usuario terá 3 chances de acertar o valor
# a cada tentativa você deve informar se o chute eh maior ou menor que o sorteado

import random

def get_input():
    while True:
        try: 
            numero_usuario = int(input("Entre com um numero: "))

        except ValueError as err:
            print("Valor inválido!")
            continue #volta para o while

        if 1 <= numero_usuario <= 15: #Evita o usuário ficar testando numero
            return numero_usuario

        print("Valor inválido! O valor deve ser entre 1 e 15")




numero_sorteio = random.randint(1,15)

for i in range(3): 

    numero_usuario = get_input()

    if numero_sorteio == numero_usuario:
        print("Parabens! ganhou")
        break

    elif numero_usuario > numero_sorteio:
        print("numero muito alto. Tente um numero menor!")

    else: 
        print("numero muito baixo. Tente um numero maior!")

#Se o for se encerra, ele printa a mensagem abaixo. Se for pelo "break", não printa
else:
    print("Suas tentativas acabaram!")