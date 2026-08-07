import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json


def buscar_sugestoes(termo):
    url = f"https://suggestqueries.google.com/complete/search?client=firefox&q={termo}"

    resposta = requests.get(url)

    dados = resposta.json()

    return dados[1]


def coletar_oportunidades():

    termos = [
        "melhor",
        "como fazer",
        "vale a pena",
        "curso de",
        "ferramenta para"
    ]

    resultados = []

    for termo in termos:
        sugestoes = buscar_sugestoes(termo)

        for sugestao in sugestoes:
            resultados.append({
                "busca": sugestao,
                "origem": "Google Suggest",
                "data": datetime.now().strftime("%d/%m/%Y")
            })

    return resultados


def salvar(dados):

    with open(
        "data/radar_resultado.json",
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


if __name__ == "__main__":

    oportunidades = coletar_oportunidades()

    salvar(oportunidades)

    print(
        f"{len(oportunidades)} oportunidades encontradas."
    )
