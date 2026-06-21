# ==========================================================
# ranking.py
# Agregação dos pesos e ranking final das estratégias
# ==========================================================

import pandas as pd


# ==========================================================
# CALCULA CONTRIBUIÇÕES GLOBAIS
# ==========================================================

def calcular_contribuicoes(
    pesos_criterios,
    pesos_economica,
    pesos_ambiental,
    pesos_tecnica
):
    """
    Calcula as contribuições globais.

    Estratégias:
    0 = Reuso
    1 = Reciclagem
    2 = Descarte

    Retorna:

    {
        "Reuso": {...},
        "Reciclagem": {...},
        "Descarte": {...}
    }
    """

    contribuicoes = {

        "Reuso": {
            "Economica":
                pesos_criterios[0] * pesos_economica[0],

            "Ambiental":
                pesos_criterios[1] * pesos_ambiental[0],

            "Tecnica":
                pesos_criterios[2] * pesos_tecnica[0]
        },

        "Reciclagem": {
            "Economica":
                pesos_criterios[0] * pesos_economica[1],

            "Ambiental":
                pesos_criterios[1] * pesos_ambiental[1],

            "Tecnica":
                pesos_criterios[2] * pesos_tecnica[1]
        },

        "Descarte": {
            "Economica":
                pesos_criterios[0] * pesos_economica[2],

            "Ambiental":
                pesos_criterios[1] * pesos_ambiental[2],

            "Tecnica":
                pesos_criterios[2] * pesos_tecnica[2]
        }
    }

    return contribuicoes


# ==========================================================
# CALCULA PESOS GLOBAIS
# ==========================================================

def calcular_pesos_globais(contribuicoes):
    """
    Soma as contribuições de cada estratégia.

    Retorna:

    {
        "Reuso": 0.62,
        "Reciclagem": 0.25,
        "Descarte": 0.13
    }
    """

    pesos_globais = {}

    for estrategia, valores in contribuicoes.items():

        pesos_globais[estrategia] = sum(
            valores.values()
        )

    return pesos_globais


# ==========================================================
# GERA RANKING
# ==========================================================

def gerar_ranking(pesos_globais):
    """
    Ordena as estratégias.

    Retorna:

    [
        ('Reuso', 0.62),
        ('Reciclagem', 0.25),
        ('Descarte', 0.13)
    ]
    """

    ranking = sorted(
        pesos_globais.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return ranking


# ==========================================================
# MELHOR ESTRATÉGIA
# ==========================================================

def obter_melhor_estrategia(ranking):
    """
    Retorna a estratégia vencedora.
    """

    return ranking[0]


# ==========================================================
# DATAFRAME DO RANKING
# ==========================================================

def criar_dataframe_ranking(ranking):
    """
    Cria tabela do ranking.
    """

    dados = []

    posicao = 1

    for estrategia, peso in ranking:

        dados.append({
            "Posição": posicao,
            "Estratégia": estrategia,
            "Peso Global": round(
                peso,
                4
            )
        })

        posicao += 1

    return pd.DataFrame(dados)


# ==========================================================
# DATAFRAME DAS CONTRIBUIÇÕES
# ==========================================================

def criar_dataframe_contribuicoes(contribuicoes):
    """
    Cria tabela detalhada das contribuições.
    """

    dados = []

    for estrategia, valores in contribuicoes.items():

        total = sum(
            valores.values()
        )

        dados.append({

            "Estratégia": estrategia,

            "Econômica":
                round(
                    valores["Economica"],
                    4
                ),

            "Ambiental-Social":
                round(
                    valores["Ambiental"],
                    4
                ),

            "Técnico-Operacional":
                round(
                    valores["Tecnica"],
                    4
                ),

            "Peso Global":
                round(
                    total,
                    4
                )
        })

    return pd.DataFrame(dados)


# ==========================================================
# PROCESSAMENTO COMPLETO
# ==========================================================

def processar_ranking(
    pesos_criterios,
    pesos_economica,
    pesos_ambiental,
    pesos_tecnica
):
    """
    Executa toda a agregação final.
    """

    contribuicoes = calcular_contribuicoes(

        pesos_criterios,

        pesos_economica,

        pesos_ambiental,

        pesos_tecnica
    )

    pesos_globais = calcular_pesos_globais(
        contribuicoes
    )

    ranking = gerar_ranking(
        pesos_globais
    )

    melhor_estrategia = obter_melhor_estrategia(
        ranking
    )

    df_ranking = criar_dataframe_ranking(
        ranking
    )

    df_contribuicoes = criar_dataframe_contribuicoes(
        contribuicoes
    )

    return {

        "contribuicoes":
            contribuicoes,

        "pesos_globais":
            pesos_globais,

        "ranking":
            ranking,

        "melhor_estrategia":
            melhor_estrategia,

        "df_ranking":
            df_ranking,

        "df_contribuicoes":
            df_contribuicoes
    }


# ==========================================================
# RELATÓRIO DE TESTE
# ==========================================================

def imprimir_ranking(resultado):

    print("\n===================================")
    print("RANKING FINAL")
    print("===================================")

    for posicao, item in enumerate(
        resultado["ranking"],
        start=1
    ):

        estrategia, peso = item

        print(
            f"{posicao}º - "
            f"{estrategia}: "
            f"{peso:.4f}"
        )

    print("===================================")

    vencedor = resultado[
        "melhor_estrategia"
    ]

    print(
        f"Melhor estratégia: "
        f"{vencedor[0]}"
    )

    print(
        f"Peso global: "
        f"{vencedor[1]:.4f}"
    )

    print("===================================\n")