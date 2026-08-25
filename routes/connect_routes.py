from flask import Blueprint, jsonify

from controllers.connect_controller import (
    create_user,
    get_users,
    get_user_by_id,
    update_user,
    delete_user
)


# Criação do Blueprint
connect_routes = Blueprint(
    "connect",
    __name__
)


# ==========================================================
# POST - Criar usuário
# ==========================================================

@connect_routes.route("/users", methods=["POST"])
def create():

    data, status_code = create_user()

    return jsonify(data), status_code


# ==========================================================
# GET - Listar usuários
# ==========================================================

@connect_routes.route("/users", methods=["GET"])
def list_users():

    data, status_code = get_users()

    return jsonify(data), status_code


# ==========================================================
# GET - Buscar usuário por ID
# ==========================================================

@connect_routes.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    data, status_code = get_user_by_id(user_id)

    return jsonify(data), status_code


# ==========================================================
# PUT - Atualizar usuário
# ==========================================================

@connect_routes.route("/users/<int:user_id>", methods=["PUT"])
def update(user_id):

    data, status_code = update_user(user_id)

    return jsonify(data), status_code


# ==========================================================
# DELETE - Excluir usuário
# ==========================================================

@connect_routes.route("/users/<int:user_id>", methods=["DELETE"])
def delete(user_id):

    data, status_code = delete_user(user_id)

    # 204 não deve retornar conteúdo
    if status_code == 204:
        return "", 204

    return jsonify(data), status_code