from flask import Flask, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)


CORS(app)

usuarios = [
    {
        "id": 1,
        "nome": "Mark o mais lindo",
        "email": "marklindo@gmail.com",
        "telefone": "11 98765-4321"
    },
    {
        "id": 2,
        "nome": "lacerdinha",
        "email": "lacerdinha@gmail.com",
        "telefone": "21 99876-5432"
    },
    {
        "id": 3,
        "nome": "pipi malvado",
        "email": "pipimalvado@gmail.com",
        "telefone": "85 98765-4321"
    }
]


@app.route("/", methods=["GET"])
def home():
    """Rota inicial da API"""
    return jsonify({"mensagem": "API de usuários - Acesse /usuarios"})


@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    """Retorna a lista de todos os usuários"""
    return jsonify(usuarios)


@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    """Cria um novo usuário"""
    novo = request.json
    novo['id'] = len(usuarios) + 1
    usuarios.append(novo)
    return jsonify(novo), 201


@app.route("/usuarios/<int:id>", methods=["PUT"])
def atualizar_usuario(id):
    """Atualiza um usuário existente"""
    for usuario in usuarios:
        if usuario["id"] == id:
            dados = request.json
            usuario["nome"] = dados.get("nome", usuario["nome"])
            usuario["email"] = dados.get("email", usuario["email"])
            usuario["telefone"] = dados.get("telefone", usuario["telefone"])
            return jsonify(usuario)
    return jsonify({"erro": "Usuário não encontrado"}), 404


@app.route("/usuarios/<int:id>", methods=["DELETE"])
def deletar_usuario(id):
    """Deleta um usuário"""
    for usuario in usuarios:
        if usuario["id"] == id:
            usuarios.remove(usuario)
            return jsonify({"mensagem": "Usuário deletado com sucesso"})
    return jsonify({"erro": "Usuário não encontrado"}), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
