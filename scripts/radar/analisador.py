import json


PALAVRAS = {
    "alto": [
        "comprar",
        "preço",
        "preco",
        "ferramenta",
        "software",
        "aplicativo",
        "curso",
        "serviço",
        "servico",
        "melhor ferramenta",
        "melhor software"
    ],

    "medio": [
        "vale a pena",
        "melhor",
        "comparação",
        "comparacao",
        "review",
        "alternativa"
    ],

    "baixo": [
        "filme",
        "filmes",
        "horário",
        "horario",
        "receita",
        "jogador"
    ]
}


def analisar_busca(texto):

    texto = texto.lower()

    score = 0
    categoria = "baixa intenção"

    for palavra in PALAVRAS["alto"]:
        if palavra in texto:
            score += 40
            categoria = "alta intenção"

    for palavra in PALAVRAS["medio"]:
        if palavra in texto:
            score += 15

    for palavra in PALAVRAS["baixo"]:
        if palavra in texto:
            score -= 30

    if score >= 70:
        monetizacao = "produto/afiliado"

    elif score >= 30:
        monetizacao = "conteúdo com monetização"

    else:
        monetizacao = "baixo potencial"


    return {
        "score": max(score, 0),
        "categoria": categoria,
        "monetizacao": monetizacao
    }


def analisar():

    with open(
        "data/radar_resultado.json",
        encoding="utf-8"
    ) as arquivo:

        dados = json.load(arquivo)


    for item in dados:

        resultado = analisar_busca(
            item["busca"]
        )

        item.update(resultado)


    dados.sort(
        key=lambda x: x["score"],
        reverse=True
    )


    with open(
        "data/oportunidades_rank.json",
        "w",
        encoding="utf-8"
    ) as arquivo:

        json.dump(
            dados[:20],
            arquivo,
            indent=4,
            ensure_ascii=False
        )


    print("Analise concluida.")
    print("Ranking atualizado.")


if __name__ == "__main__":
    analisar()