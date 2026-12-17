from flask import Flask, render_template, request

from dados import oficinas
from processamento import validar_grupo, filtrar_oficinas
# 3. Importe aqui as duas funções de processamento.py.

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
# 3. Substitua a resposta provisória abaixo pela integração da consulta.
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    tamanho, erro = validar_grupo(texto)
    resultado = None

    if erro is None:
        resultado = filtrar_oficinas(oficinas, tamanho)

    # O template oficinas.html espera as variáveis resultado e erro.
    return render_template("oficinas.html", resultado=resultado, erro=erro, pendente=False,)

if __name__ == "__main__":
    app.run()
