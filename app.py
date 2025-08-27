from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Página inicial
@app.route("/")
def index():
    return render_template("index.html")

# Lista de produtos
@app.route("/produtos")
def produtos():
    cestas = [
        {"nome": "Cesta Simples", "preco": 59.90, "descricao": "Cesta com pães, suco e frutas"},
        {"nome": "Cesta Premium", "preco": 99.90, "descricao": "Cesta com pães, prios, frutas, café e flores"},
    ]
    return render_template("produtos.html", cestas=cestas)

# Página de contato/pedido
@app.route("/pedido", methods=["POST"])
def pedido():
    nome = request.form["nome"]
    produto = request.form["produto"]
    telefone = request.form["telefone"]

    # Aqui você pode salvar no banco ou enviar para o WhatsApp
    print(f"Novo pedido: {nome} - {produto} - {telefone}")

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)