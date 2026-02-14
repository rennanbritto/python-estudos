import requests #realizar requisições na web
import json #tratar listas json
from tqdm import tqdm #faz a barra de progresso no terminal
import pandas as pd

url = "https://viacep.com.br/ws/19060100/json/"
resposta= requests.get(url)

#json geralmente vem dicionários, então colocamos num dicionário em python
dados = resposta.json()
print(dados)


#caso tenhamos uma lista "cep" com vários ceps, podemos parametrizar para usá-los com loop for

cep = ["12307720", "130882967", "14563538"]
url = "https://viacep.com.br/ws/{cep}/json/"
dados = []
for i in tqdm(cep):
    resposta = requests.get(url.format(cep=i)) #substitui o cep a cada iteração
    if resposta.status_code == 200: #significa ok
        dados.append(resposta.json()) #transoforma em json e coloca em dados

dataset = pd.DataFrame(dados) #faz um dataframe

with open("ceps.json", "w", enconding='utf-8') as open_file:
    json.dump(dados, open_file, ensure_ascii=False, indent=4)