from backend.model.entidade.pessoa import Pessoa
from flask import Flask, request, jsonify, render_template
from backend.controller.pessoa_controller import PessoaController

app = Flask(__name__, template_folder="frontend/html", static_folder="frontend/static")
controller = PessoaController()


@app.route("/")
def index():
    return render_template("/index.html", lista_pessoas=controller.listar_todos())


@app.route("/pessoas")
def listar_pessoas():
    return jsonify([obj.__dict__ for obj in controller.listar_todos()])


@app.route("/pessoas/<int:identificador>")
def buscar_pessoa(identificador):
    pessoa = controller.buscar_por_id(identificador)
    if pessoa:
        return jsonify(pessoa.__dict__)
    else:
        return jsonify({"mensagem": "Pessoa não encontrada!"}), 404


@app.route("/pessoas", methods=["POST"])
def inserir_pessoas_form():
    nome = request.form.get("nome")
    idade = request.form.get("idade")
    pessoa = controller.salvar(Pessoa(id, nome, idade))
    if pessoa.id:
        return jsonify({"mensagem": "Pessoa salva com sucesso!"})
    return jsonify({"mensagem": "Erro ao salvar pessoa!"})


@app.route("/pessoas/<int:id>", methods=["PUT"])
def editar_pessoa(id):

    nome = request.form.get("nome")
    idade = request.form.get("idade")
    pessoa = Pessoa(id, nome, idade)

    controller.atualizar(pessoa)

    return jsonify({"mensagem": "Pessoa editada com sucesso!"})


@app.route("/pessoas/<int:id>", methods=["DELETE"])
def remover_pessoa(id):
    controller.excluir(id)
    return "", 204


app.run(debug=True)
