# ==========================================================
# consistencia.py
# Cálculo da consistência do método AHP
# ==========================================================

import numpy as np


# ==========================================================
# ÍNDICE RANDÔMICO (RI)
# Saaty (1980)
# ==========================================================

RI = {
    1: 0.00,
    2: 0.00,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49
}


# ==========================================================
# λmax
# ==========================================================

def calcular_lambda_max(matriz, pesos):
    """
    Calcula λmax a partir da matriz
    e do vetor de prioridades.

    Parâmetros
    ----------
    matriz : numpy.ndarray

    pesos : numpy.ndarray

    Retorno
    -------
    float
    """

    n = matriz.shape[0]

    produto = np.dot(matriz, pesos)

    lambda_vetor = produto / pesos

    lambda_max = np.sum(lambda_vetor) / n

    return lambda_max


# ==========================================================
# CI
# ==========================================================

def calcular_ci(lambda_max, n):
    """
    Índice de Consistência

    CI = (λmax - n)/(n - 1)
    """

    if n <= 1:
        return 0.0

    return (lambda_max - n) / (n - 1)


# ==========================================================
# CR
# ==========================================================

def calcular_cr(ci, n):
    """
    Razão de Consistência

    CR = CI / RI
    """

    ri = RI.get(n)

    if ri is None:
        raise ValueError(
            f"Não existe RI definido para matrizes {n}x{n}"
        )

    if ri == 0:
        return 0.0

    return ci / ri


# ==========================================================
# VALIDAÇÃO
# ==========================================================

def validar_consistencia(cr, limite=0.10):
    """
    Verifica se a matriz é consistente.

    Retorna:
    True  -> consistente
    False -> inconsistente
    """

    return cr <= limite


# ==========================================================
# RELATÓRIO COMPLETO
# ==========================================================

def analisar_consistencia(matriz, pesos):
    """
    Executa toda a análise de consistência.

    Retorna um dicionário contendo:

    lambda_max
    ci
    cr
    valido
    """

    n = matriz.shape[0]

    lambda_max = calcular_lambda_max(
        matriz,
        pesos
    )

    ci = calcular_ci(
        lambda_max,
        n
    )

    cr = calcular_cr(
        ci,
        n
    )

    valido = validar_consistencia(
        cr
    )

    return {
        "lambda_max": lambda_max,
        "ci": ci,
        "cr": cr,
        "valido": valido
    }


# ==========================================================
# IMPRESSÃO OPCIONAL
# ==========================================================

def imprimir_relatorio(resultado):
    """
    Exibe relatório formatado
    para testes locais.
    """

    print("\n===================================")
    print("ANÁLISE DE CONSISTÊNCIA")
    print("===================================")

    print(
        f"Lambda Máximo : "
        f"{resultado['lambda_max']:.4f}"
    )

    print(
        f"CI            : "
        f"{resultado['ci']:.4f}"
    )

    print(
        f"CR            : "
        f"{resultado['cr']:.4f}"
    )

    print(
        f"Consistente   : "
        f"{resultado['valido']}"
    )

    print("===================================\n")