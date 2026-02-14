txt ="Novas palavras"

nome_arquivo = "historia_02.txt"

#o w escreve por cima, se tiver coisa, ele apaga
with open(nome_arquivo, mode ="w") as open_file:
    open_file.write(txt)

#o a é append, adiciona ao final
with open(nome_arquivo, mode ="a") as open_file:
    open_file.write(txt)