# ==========================================================
# app.py
# Sistema AHP para Gestão de Fim de Vida de Módulos FV
# ==========================================================

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for
)

from backend.ahp import processar_ahp
from backend.ranking import processar_ranking

# ==========================================================
# CONFIGURAÇÃO
# ==========================================================

app = Flask(__name__)
"ahp_fim_vida_modulos_fv"
app.secret_key = "SUBSTITUIR_POR_CHAVE_SEGURA"

# ==========================================================
# FUNÇÕES AUXILIARES
# ==========================================================

def inicializar_sessao():

    session["etapa"] = 1

    session["criterios"] = None

    session["economica"] = None

    session["ambiental"] = None

    session["tecnica"] = None

    session["resultado_final"] = None


def calcular_progresso(etapa):

    progresso = {
        1: 20,
        2: 40,
        3: 60,
        4: 80,
        5: 100
    }

    return progresso.get(etapa, 0)


def tempo_restante(etapa):

    tempo = {
        1: "~2 minutos",
        2: "~1 minuto e 30 segundos",
        3: "~1 minuto",
        4: "~30 segundos",
        5: "Concluído"
    }

    return tempo.get(etapa, "")


# ==========================================================
# ROTA PRINCIPAL
# ==========================================================

@app.route("/", methods=["GET", "POST"])
def index():

    # ------------------------------------------------------
    # PRIMEIRO ACESSO
    # ------------------------------------------------------

    if "etapa" not in session:

        inicializar_sessao()

    etapa = session["etapa"]

    erro = None

    # ------------------------------------------------------
    # PROCESSAMENTO
    # ------------------------------------------------------

    if request.method == "POST":

        try:

            # ==================================================
            # ETAPA 1
            # CRITÉRIOS
            # ==================================================

            if etapa == 1:

                comparacoes = [

                    float(request.form["c12"]),
                    float(request.form["c13"]),
                    float(request.form["c23"])

                ]

                resultado = processar_ahp(
                    comparacoes
                )

                if resultado["valido"]:

                    session["criterios"] = (
                        resultado["pesos"].tolist()
                    )

                    session["etapa"] = 2

                    return redirect(
                        url_for("index")
                    )

                else:

                    erro = (
                        f"CR = {resultado['cr']:.4f}. "
                        "Reveja os julgamentos."
                    )

            # ==================================================
            # ETAPA 2
            # ECONÔMICA
            # ==================================================

            elif etapa == 2:

                comparacoes = [

                    float(request.form["e12"]),
                    float(request.form["e13"]),
                    float(request.form["e23"])

                ]

                resultado = processar_ahp(
                    comparacoes
                )

                if resultado["valido"]:

                    session["economica"] = (
                        resultado["pesos"].tolist()
                    )

                    session["etapa"] = 3

                    return redirect(
                        url_for("index")
                    )

                else:

                    erro = (
                        f"CR = {resultado['cr']:.4f}. "
                        "Reveja os julgamentos."
                    )

            # ==================================================
            # ETAPA 3
            # AMBIENTAL
            # ==================================================

            elif etapa == 3:

                comparacoes = [

                    float(request.form["a12"]),
                    float(request.form["a13"]),
                    float(request.form["a23"])

                ]

                resultado = processar_ahp(
                    comparacoes
                )

                if resultado["valido"]:

                    session["ambiental"] = (
                        resultado["pesos"].tolist()
                    )

                    session["etapa"] = 4

                    return redirect(
                        url_for("index")
                    )

                else:

                    erro = (
                        f"CR = {resultado['cr']:.4f}. "
                        "Reveja os julgamentos."
                    )

            # ==================================================
            # ETAPA 4
            # TÉCNICA
            # ==================================================

            elif etapa == 4:

                comparacoes = [

                    float(request.form["t12"]),
                    float(request.form["t13"]),
                    float(request.form["t23"])

                ]

                resultado = processar_ahp(
                    comparacoes
                )

                if resultado["valido"]:

                    session["tecnica"] = (
                        resultado["pesos"].tolist()
                    )

                    ranking = processar_ranking(

                        pesos_criterios=session["criterios"],

                        pesos_economica=session["economica"],

                        pesos_ambiental=session["ambiental"],

                        pesos_tecnica=session["tecnica"]
                    )

                    session["resultado_final"] = {

                        "ranking": ranking[
                            "df_ranking"
                        ].to_html(
                            classes=(
                                "table "
                                "table-striped "
                                "table-bordered"
                            ),
                            index=False
                        ),

                        "contribuicoes": ranking[
                            "df_contribuicoes"
                        ].to_html(
                            classes=(
                                "table "
                                "table-striped "
                                "table-bordered"
                            ),
                            index=False
                        ),

                        "melhor": ranking[
                            "melhor_estrategia"
                        ][0],

                        "peso": round(
                            ranking[
                                "melhor_estrategia"
                            ][1],
                            4
                        )
                    }

                    session["etapa"] = 5

                    return redirect(
                        url_for("index")
                    )

                else:

                    erro = (
                        f"CR = {resultado['cr']:.4f}. "
                        "Reveja os julgamentos."
                    )

        except Exception as e:

            erro = str(e)

    # ------------------------------------------------------
    # RENDERIZAÇÃO
    # ------------------------------------------------------

    return render_template(

        "index.html",

        etapa=session["etapa"],

        progresso=calcular_progresso(
            session["etapa"]
        ),

        tempo=tempo_restante(
            session["etapa"]
        ),

        resultado=session[
            "resultado_final"
        ],

        erro=erro
    )


# ==========================================================
# REINICIAR
# ==========================================================

@app.route("/reiniciar")
def reiniciar():

    session.clear()

    return redirect(
        url_for("index")
    )


# ==========================================================
# EXECUÇÃO
# ==========================================================
if __name__ == "__main__":
    import os

    # O Render define a porta automaticamente através da variável PORT.
    # Se estiver rodando local no PyCharm, ele mantém a sua porta 5005.
    port = int(os.environ.get("PORT", 5005))

    # Em produção (Render), desativamos o debug e permitimos conexões externas (0.0.0.0)
    if "PORT" in os.environ:
        app.run(host="0.0.0.0", port=port, debug=False)
    else:
        app.run(port=port, debug=True)