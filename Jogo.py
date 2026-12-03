import math
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Tela Inicial"

@app.route("/nova-janela")
def nova_janela():
    return "<h1>Esta é a nova janela do programa</h1>"

if __name__ == "__main__":
    app.run(debug=True)
