# ==========================================================
# ahp.py
# Funções principais do método AHP
# ==========================================================

import numpy as np


# ==========================================================
# CRIA MATRIZ DE COMPARAÇÃO PARITÁRIA
# ==========================================================

def criar_matriz(comparacoes):
    """
    Recebe uma lista contendo:

    Exemplo para 3 elementos:

    comparacoes = [5, 7, 3]

    Onde:

    Item 1 vs Item 2 = 5
    Item 1 vs Item 3 = 7
    Item 2 vs Item 3 = 3

    Retorna:

    [[1,   5,   7],
     [1/5, 1,   3],
     [1/7, 1/3, 1]]
    """

    if len(comparacoes) != 3:
        raise ValueError(
            "Para matrizes 3x3 são necessários exatamente 3 julgamentos."
        )

    a12, a13, a23 = comparacoes

    matriz = np.array([
        [1,      a12,      a13],
        [1/a12,  1,        a23],
        [1/a13,  1/a23,    1]
    ])

    return matriz


# ==========================================================
# SOMA DAS COLUNAS
# ==========================================================

def somar_colunas(matriz):

    return np.sum(matriz, axis=0)


# ==========================================================
# NORMALIZA MATRIZ
# ==========================================================

def normalizar_matriz(matriz):

    soma_colunas = somar_colunas(matriz)

    matriz_normalizada = matriz / soma_colunas

    return matriz_normalizada


# ==========================================================
# CALCULA VETOR DE PRIORIDADE
# ==========================================================

def calcular_pesos(matriz):

    matriz_normalizada = normalizar_matriz(matriz)

    pesos = np.mean(
        matriz_normalizada,
        axis=1
    )

    return pesos


# ==========================================================
# CALCULA λmax
# ==========================================================

def calcular_lambda_max(matriz, pesos):

    soma_colunas = somar_colunas(matriz)

    lambda_max = np.sum(
        soma_colunas * pesos
    )

    return lambda_max


# ==========================================================
# CALCULA CI
# ==========================================================

def calcular_ci(lambda_max):

    n = 3

    ci = (lambda_max - n) / (n - 1)

    return ci


# ==========================================================
# CALCULA CR
# ==========================================================

def calcular_cr(ci):

    RI = 0.58

    cr = ci / RI

    return cr


# ==========================================================
# VERIFICA CONSISTÊNCIA
# ==========================================================

def validar_consistencia(cr):

    return cr <= 0.10


# ==========================================================
# PROCESSAMENTO COMPLETO
# ==========================================================

def processar_ahp(comparacoes):
    """
    Executa todas as etapas do AHP.

    Entrada:

    [5,7,3]

    Saída:

    {
        "matriz": ...,
        "pesos": ...,
        "lambda_max": ...,
        "ci": ...,
        "cr": ...,
        "valido": ...
    }
    """

    matriz = criar_matriz(comparacoes)

    pesos = calcular_pesos(matriz)

    lambda_max = calcular_lambda_max(
        matriz,
        pesos
    )

    ci = calcular_ci(lambda_max)

    cr = calcular_cr(ci)

    valido = validar_consistencia(cr)

    return {
        "matriz": matriz,
        "pesos": pesos,
        "lambda_max": lambda_max,
        "ci": ci,
        "cr": cr,
        "valido": valido
    }