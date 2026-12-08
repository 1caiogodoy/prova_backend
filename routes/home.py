# Autor: Caio de Godoy Araújo
"""Rota raiz ('/'): mostra em JSON as rotas disponíveis da API."""
from flask import Blueprint

from utils import sucesso

home_bp = Blueprint("home", __name__)

ROTAS = {
    "autenticacao": [
        {"metodo": "POST", "rota": "/cadastro", "acesso": "público", "descricao": "Cadastrar usuário"},
        {"metodo": "POST", "rota": "/login", "acesso": "público", "descricao": "Login (retorna o JWT)"},
        {"metodo": "GET", "rota": "/perfil", "acesso": "token", "descricao": "Perfil do usuário autenticado"},
    ],
    "autores": [
        {"metodo": "GET", "rota": "/autores", "acesso": "público", "descricao": "Listar autores"},
        {"metodo": "GET", "rota": "/autores/<id>", "acesso": "público", "descricao": "Consultar autor"},
        {"metodo": "POST", "rota": "/autores", "acesso": "público", "descricao": "Cadastrar autor"},
        {"metodo": "PUT", "rota": "/autores/<id>", "acesso": "público", "descricao": "Atualizar autor"},
        {"metodo": "DELETE", "rota": "/autores/<id>", "acesso": "público", "descricao": "Excluir autor"},
    ],
    "livros": [
        {"metodo": "GET", "rota": "/livros", "acesso": "público", "descricao": "Listar livros com autor"},
        {"metodo": "GET", "rota": "/livros/<id>", "acesso": "público", "descricao": "Consultar livro"},
        {"metodo": "POST", "rota": "/livros", "acesso": "administrador", "descricao": "Cadastrar livro"},
        {"metodo": "PUT", "rota": "/livros/<id>", "acesso": "administrador", "descricao": "Atualizar livro"},
        {"metodo": "DELETE", "rota": "/livros/<id>", "acesso": "administrador", "descricao": "Excluir livro"},
    ],
}


@home_bp.route("/", methods=["GET"])
def inicio():
    return sucesso(
        {"api": "API REST - Biblioteca", "autenticacao_header": "Authorization: Bearer <token>", "rotas": ROTAS},
        "Bem-vindo! Rotas disponíveis abaixo.",
    )
