import json
from urllib.request import urlopen
import matplotlib.pyplot as plt

def buscar(codigo):
    url = f"https://apisidra.ibge.gov.br/values/t/1612/n6/{codigo}/v/214/p/all/c81/2713"
    with urlopen(url) as resposta:
        dados = json.load(resposta)

    producao = {}
    for linha in dados[1:]:
        if linha["V"].isdigit():   # pula "-", "..." e outros símbolos
            producao[int(linha["D3N"])] = int(linha["V"])
    return producao

barreiras = buscar("2903201")
lem = buscar("2919553")

for ano in [2000, 2001]:
    total = barreiras.get(ano, 0) + lem.get(ano, 0)
    print(ano, "- soma das duas:", total)

maior = max(barreiras, key=barreiras.get)
print("Recorde de Barreiras:", maior, barreiras[maior])

plt.plot(barreiras.keys(), barreiras.values(), label="Barreiras")
plt.plot(lem.keys(), lem.values(), label="Luís Eduardo Magalhães")
plt.title("Produção de soja")
plt.xlabel("Ano")
plt.ylabel("Toneladas")
plt.legend()
plt.show()
