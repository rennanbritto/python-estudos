#pares de chave:valor (nessa ordem) | key:value
#cada par é separado por vírgulas
#pode ter listas dentro como "valor"

dados_teo = { "sobrenome":"Calvo", 
             "nome":"Téo", 
             "filhos":True, 
             "formacao":["estatística", "bigdata datascience"],
             "cargos":[
                 {"nome": "ds jr.", "empresa":"tapps"},
                 {"nome": "ds pl.", "empresa":"sas"},
                 {"nome": "ds sr.", "empresa":"boticario"},
                 {"nome": "ds espec.", "empresa":"via varejo"},
             ],
             }

#ultima empresa que o teo trabalhou: via avrejo
#como num dicionário, vai em "cargos", retorna uma lista, lá vai no último [-1] e puxa a chave "empresa"
print(dados_teo["cargos"][-1]["empresa"])


dados_teo["estado civil"] = "casado" #add uma nova chave
print(dados_teo.keys()) #puxa as chaves
print(dados_teo.values()) #puxa os valores

#usando loop
for i in dados_teo:
    print(i, "=", dados_teo[i])

#outra maneira
for chave, valor in dados_teo.items():
      print(chave, "=", valor)