# caderno = dict()

# caderno["maçã"] = 0.67
# caderno["leite"] = 1.49
# caderno["abacate"] = 1.49

# print(caderno)
# print(caderno["abacate"])

cache = {}

def pega_pagina(url):
    if cache.get(url):
        return cache[url]
    else:
        dados = pega_dados_do_servidor(url)
        cache[url] = dados
        return dados

def pega_dados_do_servidor(algo):
    print("he")
    