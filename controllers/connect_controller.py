from flask import request

from data.connect_data import users, generate_id


# ==========================================================
# CREATE - Criar usuário
# ==========================================================

def create_user():

    data = request.get_json()

    # Verifica se o JSON foi enviado
    if not data:
        return {
            "error": "O corpo da requisição é obrigatório"
        }, 400

    # Verifica os campos obrigatórios
    if "name" not in data or "email" not in data:
        return {
            "error": "Nome e e-mail são obrigatórios"
        }, 400

    # Cria o novo usuário
    new_user = {
        "id": generate_id(),
        "name": data["name"],
        "email": data["email"]
    }

    # Adiciona o usuário à lista
    users.append(new_user)

    return new_user, 201


# ==========================================================
# READ - Listar usuários
# ==========================================================

def get_users():

    return users, 200


# ==========================================================
# READ - Buscar usuário por ID
# ==========================================================

def get_user_by_id(user_id):

    # Procura o usuário pelo ID
    for user in users:

        if user["id"] == user_id:
            return user, 200

    # Caso não encontre
    return {
        "error": "Usuário não encontrado",
        "id": user_id
    }, 404


# ==========================================================
# UPDATE - Atualizar usuário
# ==========================================================

def update_user(user_id):

    data = request.get_json()

    # Verifica se o JSON foi enviado
    if not data:
        return {
            "error": "Dados para atualização são obrigatórios"
        }, 400

    # Procura o usuário
    for user in users:

        if user["id"] == user_id:

            # Atualiza o nome caso tenha sido enviado
            if "name" in data:
                user["name"] = data["name"]

            # Atualiza o e-mail caso tenha sido enviado
            if "email" in data:
                user["email"] = data["email"]

            return user, 200

    # Caso não encontre
    return {
        "error": "Usuário não encontrado",
        "id": user_id
    }, 404


# ==========================================================
# DELETE - Excluir usuário
# ==========================================================

def delete_user(user_id):

    # enumerate fornece o índice e o usuário
    for index, user in enumerate(users):

        if user["id"] == user_id:

            # Remove o usuário da lista
            users.pop(index)

            # 204 = sucesso sem conteúdo
            return "", 204

    # Caso não encontre
    return {
        "error": "Usuário não encontrado",
        "id": user_id
    }, 404