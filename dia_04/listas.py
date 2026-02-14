#listas não são arrays/vetores como em C. Podemos ter lista dentro de lista, por exemplo.
idades = [28, 42, 24, 35, 39, 28, 40]
rennan = ["rennan gabriel", "homem", "22", ["verde", "branco", "bege", "amarelo", "azul"]]

sum(idades) #soma 
len(idades) #length, tamanho da lista
min(idades) #minimo
max(idades) #maximo
type(idades) #mostra o tipo do objeto, no caso, entrega uma lista
rennan.append("jacarei") #adiciona no final

#Lista dentro de lista, concatena as posições visadas
print(rennan[3][2]) #na posição 3 de rennan, vai na posição 2 para descobrir a cor preferida. 

#acessar a ultima posição, basta colocar -1
rennan[-1][2]

#[start, stop]
#limitar a consulta
rennan[0:3] #pega nome, gênero e idade

#pegar as duas ultimas cores
rennan[3][-2:]

#[start, stop, step] step é de quantos em quantos, exemplo de duas em duas posições
rennan[::2]

