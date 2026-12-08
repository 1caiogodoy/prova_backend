# Autor: Caio de Godoy Araújo
"""Ponto de entrada da API da Biblioteca (Flask + SQLite + JWT + Blueprints)."""
from datetime import timedelta

from flask import Flask
from flask_jwt_extended import JWTManager

from database import init_db
from routes import registrar_blueprints
from utils import erro


def create_app():
    app = Flask(__name__)
    app.config["JWT_SECRET_KEY"] = "chaveultrasecreta"
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
    app.json.ensure_ascii = False  # acentos legíveis no JSON

    jwt = JWTManager(app)
    init_db()
    registrar_blueprints(app)

    # ---------- Erros do JWT em formato padronizado ----------
    @jwt.unauthorized_loader
    def token_ausente(motivo):
        return erro("Token não informado.", 401)

    @jwt.invalid_token_loader
    def token_invalido(motivo):
        return erro("Token inválido.", 401)

    @jwt.expired_token_loader
    def token_expirado(header, payload):
        return erro("Token expirado. Faça login novamente.", 401)

    # ---------- Erros HTTP gerais ----------
    @app.errorhandler(404)
    def nao_encontrado(e):
        return erro("Rota não encontrada.", 404)

    @app.errorhandler(405)
    def metodo_nao_permitido(e):
        return erro("Método não permitido para esta rota.", 405)

    @app.errorhandler(500)
    def erro_interno(e):
        return erro("Erro interno do servidor.", 500)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
