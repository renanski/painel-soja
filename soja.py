import json
from urllib.request import urlopen

# tabela 1612, Barreiras (2903201), toneladas (214), soja (2713)
url = "https://apisidra.ibge.gov.br/values/t/1612/n6/2903201/v/214/p/all/c81/2713"

with urlopen(url) as resposta:
    dados = json.load(resposta)

for linha in dados[1:]:
    print(linha["D3N"], "-", linha["V"])

maior = 0
ano_maior = ""

for linha in dados[1:]:
    if linha["V"] != "-":
        valor = int(linha["V"])
        if valor > maior:
            maior = valor
            ano_maior = linha["D3N"]

print("Recorde:", ano_maior, maior)

import matplotlib.pyplot as plt

anos = []
producao = []

for linha in dados[1:]:
    if linha["V"] != "-":
        anos.append(int(linha["D3N"]))
        producao.append(int(linha["V"]))

plt.plot(anos, producao)
plt.title("Produção de soja em Barreiras (BA)")
plt.xlabel("Ano")
plt.ylabel("Toneladas")
plt.show()
