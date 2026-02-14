#Dado um intervalo, se for divisível por quatro, imprima. Usando laço while

count = 4

while count <=100:
    resto = count % 4
    if resto == 0:
        print(count)
    #Em python não tem ++: count++
    count += 1


#em for

for numero in range(4, 101):
    if numero % 4 == 0: #se o resto da divisão da iteração por 4 for zero
        print(numero)