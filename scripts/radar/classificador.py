import json


def carregar_mercados():

    with open(
        "data/regras/mercados.json",
        encoding="utf-8"
    ) as arquivo:

        return json.load(arquivo)


def classificar(busca, mercados):

    texto = busca.lower()

    resultado = {
        "mercado": "indefinido",
        "monetizacao": [],
        "potencial_mercado": 0
    }

    ordem = [
        "financas",
        "software",
        "educacao",
        "produtos_fisicos"
    ]

    for nome in ordem:

        dados = mercados[nome]

        for termo in dados["termos"]:

            if termo.lower() in texto:

                resultado["mercado"] = nome
                resultado["monetizacao"] = dados["monetizacao"]
                resultado["potencial_mercado"] = dados["potencial"]

                return resultado

    return resultado


def executar():

    with open(
        "data/oportunidades_rank.json",
        encoding="utf-8"
    ) as arquivo:

        oportunidades = json.load(arquivo)


    mercados = carregar_mercados()


    for oportunidade in oportunidades:

        dados = classificar(
            oportunidade["busca"],
            mercados
        )

        oportunidade.update(dados)


    with open(
        "data/oportunidades_comerciais.json",
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            oportunidades,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


    print("Classificação comercial concluída.")
    print("Arquivo criado: oportunidades_comerciais.json")


if __name__ == "__main__":
    executar()