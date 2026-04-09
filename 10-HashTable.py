# caderno = dict()

# caderno["maçã"] = 0.67
# caderno["leite"] = 1.49
# caderno["abacate"] = 1.49

# print(caderno)
# print(caderno["abacate"])

votaram = {}

valor = votaram.get("Tom")

def verifica_eleitor(nome):
    if votaram.get(nome):
        print("Mande embora!")
    else:
        votaram[nome] = True
        print("Deixe votar!")
        
verifica_eleitor("Tom")
verifica_eleitor("Mike")
verifica_eleitor("Mike")