# Autor: Caio de Godoy Araújo
"""Autenticação: cadastro, login (gera JWT) e perfil do usuário autenticado."""
import sqlite3

from flask import Blueprint, request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required
from werkzeug.security import check_password_hash, generate_password_hash

from database import get_connection
from utils import erro, sucesso, texto_valido

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/cadastro", methods=["POST"])
def cadastro():
    dados = request.get_json(silent=True) or {}
    nome, email, senha = dados.get("nome"), dados.get("email"), dados.get("senha")

    if not (texto_valido(nome) and texto_valido(email) and texto_valido(senha)):
        return erro("Os campos 'nome', 'email' e 'senha' são obrigatórios.", 400)

    # Segurança: todo cadastro público vira 'usuario'. Administrador só existe via seed.
    try:
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, 'usuario')",
                (nome.strip(), email.strip().lower(), generate_password_hash(senha)),
            )
            novo_id = cursor.lastrowid
    except sqlite3.IntegrityError:
        return erro("Já existe um usuário com este e-mail.", 409)

    return sucesso(
        {"id": novo_id, "nome": nome.strip(), "email": email.strip().lower(), "perfil": "usuario"},
        "Usuário cadastrado com sucesso.",
        201,
    )


@auth_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json(silent=True) or {}
    email, senha = dados.get("email"), dados.get("senha")

    if not (texto_valido(email) and texto_valido(senha)):
        return erro("Os campos 'email' e 'senha' são obrigatórios.", 400)

    with get_connection() as conn:
        usuario = conn.execute(
            "SELECT * FROM usuarios WHERE email = ?", (email.strip().lower(),)
        ).fetchone()

    if usuario is None or not check_password_hash(usuario["senha"], senha):
        return erro("E-mail ou senha incorretos.", 401)

    # flask-jwt-extended 4.x: a identity precisa ser string; o perfil vai como claim extra
    token = create_access_token(
        identity=str(usuario["id"]),
        additional_claims={"perfil": usuario["perfil"]},
    )
    return sucesso({"access_token": token, "perfil": usuario["perfil"]}, "Login realizado com sucesso.")


@auth_bp.route("/perfil", methods=["GET"])
@jwt_required()
def perfil():
    usuario_id = int(get_jwt_identity())
    with get_connection() as conn:
        usuario = conn.execute(
            "SELECT id, nome, email, perfil FROM usuarios WHERE id = ?", (usuario_id,)
        ).fetchone()

    if usuario is None:
        return erro("Usuário do token não existe mais.", 404)
    return sucesso(dict(usuario))
