from flask import Flask
from routes.connect_routes import connect_routes

app = Flask(__name__)

# Registra as rotas da API
app.register_blueprint(connect_routes, url_prefix="/api")


# Rota inicial para verificar se a API está funcionando
@app.route("/", methods=["GET"])
def home():
    return {
        "message": "API Connect funcionando!",
        "status": "online"
    }, 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )