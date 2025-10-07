from flask import Flask
from openai_routes import openai_bp
from utils import make_error_response
from config import load_config


def create_app():
    app = Flask(__name__)
    load_config(app)

    # registrar blueprint
    app.register_blueprint(openai_bp)

    # handlers globais de erro
    @app.errorhandler(404)
    def not_found(e):
        return make_error_response("Endpoint nao encontrado", 404)

    @app.errorhandler(500)
    def server_error(e):
        return make_error_response("Erro interno do servidor", 500)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
