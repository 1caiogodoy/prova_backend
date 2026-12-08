# Autor: Caio de Godoy Araújo
"""CRUD de autores."""
import sqlite3

from flask import Blueprint, request

from database import get_connection
from utils import erro, sucesso, texto_valido

autores_bp = Blueprint("autores", __name__, url_prefix="/autores")


def buscar_autor(conn, autor_id):
    return conn.execute("SELECT * FROM autores WHERE id = ?", (autor_id,)).fetchone()


def validar_autor(dados):
    """Retorna mensagem de erro ou None se os dados forem válidos."""
    if not texto_valido(dados.get("nome")):
        return "O campo 'nome' é obrigatório."
    nacionalidade = dados.get("nacionalidade")
    if nacionalidade is not None and not isinstance(nacionalidade, str):
        return "O campo 'nacionalidade' deve ser texto."
    return None


@autores_bp.route("", methods=["GET"])
def listar():
    with get_connection() as conn:
        linhas = conn.execute("SELECT * FROM autores ORDER BY id").fetchall()
    return sucesso([dict(l) for l in linhas])


@autores_bp.route("/<int:autor_id>", methods=["GET"])
def consultar(autor_id):
    with get_connection() as conn:
        autor = buscar_autor(conn, autor_id)
    if autor is None:
        return erro("Autor não encontrado.", 404)
    return sucesso(dict(autor))


@autores_bp.route("", methods=["POST"])
def cadastrar():
    dados = request.get_json(silent=True) or {}
    problema = validar_autor(dados)
    if problema:
        return erro(problema, 400)

    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)",
            (dados["nome"].strip(), dados.get("nacionalidade")),
        )
        autor = buscar_autor(conn, cursor.lastrowid)
    return sucesso(dict(autor), "Autor cadastrado com sucesso.", 201)


@autores_bp.route("/<int:autor_id>", methods=["PUT"])
def atualizar(autor_id):
    dados = request.get_json(silent=True) or {}
    problema = validar_autor(dados)
    if problema:
        return erro(problema, 400)

    with get_connection() as conn:
        if buscar_autor(conn, autor_id) is None:
            return erro("Autor não encontrado.", 404)
        conn.execute(
            "UPDATE autores SET nome = ?, nacionalidade = ? WHERE id = ?",
            (dados["nome"].strip(), dados.get("nacionalidade"), autor_id),
        )
        autor = buscar_autor(conn, autor_id)
    return sucesso(dict(autor), "Autor atualizado com sucesso.")


@autores_bp.route("/<int:autor_id>", methods=["DELETE"])
def excluir(autor_id):
    try:
        with get_connection() as conn:
            if buscar_autor(conn, autor_id) is None:
                return erro("Autor não encontrado.", 404)
            conn.execute("DELETE FROM autores WHERE id = ?", (autor_id,))
    except sqlite3.IntegrityError:
        return erro("Não é possível excluir: o autor possui livros cadastrados.", 409)
    return sucesso(mensagem="Autor excluído com sucesso.")
