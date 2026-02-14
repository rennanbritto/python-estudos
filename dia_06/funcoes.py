# precisa ter o def, nome e parâmetros
def juros_compostos(aporte, taxa, anos):
    return aporte * (1 + taxa) ** anos

#em caso de chamada da função, tem que colocar os valores na ordem
#mas, pode trocar a ordem caso declare: (taxa=0.3, anos=10, aporte=10000)


#type hints, deixar claro que o aporte e anos são int e taxa é float. Indica qual o tipo do que deve-se inserir
#abaixo inclui também a tipagem. Usa-se """ --- """, no espaço, escreve explicando sobre a função

def juros_compostoss(aporte:int, taxa:float, anos:int):
    """
    juros_compostos serve para calcular o retorno financeiro a partir de uma aporte.
    deve-se considerar o valor, taxa de juros eo tempo para cálculo correto.

    aporte: 
        um número inteiro, que represente um valor em reais

    taxa: 
        um número float entre 0 e  que represente o valor da taxa de juros

    anos:
        um número inteiro >= 1 que represente o tempo que o investimento terá liquidez

    """

    return aporte * (1 + taxa) ** anos

#função que não tem variável e retorna nada. Exemplo: exibir uma determinada mensagem várias vezes dentro do código
def clique_aqui():
    print("clique aqui, user!")

def par__impar(numero:int):
    if numero % 2 == 0:
        print("é par")
    else:
        print("é impar")


#exemplo do uso de duas funções para uma responsabilidade 
def soma(a:float, b:float):
    return a + b

def media(a:float, b:float):
    return soma(a, b) /2 

#argumento opcional: declare-o como zero e coloque-o após o obrigatórios
#exemplo, numa escola onde profs aplicam 2 ou 3 provas, a terceira (c) é opcional
#IMPORTANTE: a logica dá função não funciona, apenas para exemplo. Já que o número 3 influencia na média

def media_a(a:float, b:float, c=0):
    return soma(a, b, c) /3

#para o caso do exemplo, um código que funcione:
def soma(valores:list):
    return sum(valores)

def media(valores:list):
    return soma(valores) / len (valores)

#outra versão, utilizando o *args: ele permite que tenha mais que as obrigatórias
#no exemplo da escola, os profs devem dar pelo menos 2 duas provas (a,b), o args entra para algum que dê 3,4,5,6... 
def soma(a:float, b:float, *args):
    valores = [a,b] + list(args)
    return sum(valores)

def media(a:float, b:float, *args):
    return soma(a, b, *args) / (len(args)+2)

