# Simulação de banco de dados utilizando uma lista
users = [
    {
        "id": 1,
        "name": "Usuário Teste",
        "email": "teste@apiconnect.com"
    }
]


def generate_id():
    """
    Gera um ID incremental para um novo usuário.
    """

    if not users:
        return 1

    return max(user["id"] for user in users) + 1