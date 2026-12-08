# Autor: Caio de Godoy Araújo
"""Centraliza o registro dos Blueprints para manter o app.py enxuto."""
from routes.auth import auth_bp
from routes.autores import autores_bp
from routes.home import home_bp
from routes.livros import livros_bp


def registrar_blueprints(app):
    app.register_blueprint(home_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(autores_bp)
    app.register_blueprint(livros_bp)
