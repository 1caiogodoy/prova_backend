# Autor: Caio de Godoy Araújo
"""CRUD de livros (JOIN com autores). Escrita restrita a administradores."""
from flask import Blueprint, request

from database import get_connection
from utils import admin_required, erro, inteiro_valido, sucesso, texto_valido

livros_bp = Blueprint("livros", __name__, url_prefix="/livros")

# JOIN reutilizado em todas as consultas de leitura
SELECT_LIVROS = """
    SELECT l.id, l.titulo, l.ano,
           a.id AS autor_id, a.nome AS autor_nome, a.nacionalidade AS autor_nacionalidade
    FROM livros l
    JOIN autores a ON a.id = l.autor_id
"""


def formatar(linha):
    """Transforma a linha do JOIN em JSON com o autor aninhado."""
    return {
        "id": linha["id"],
        "titulo": linha["titulo"],
        "ano": linha["ano"],
        "autor": {
            "id": linha["autor_id"],
            "nome": linha["autor_nome"],
            "nacionalidade": linha["autor_nacionalidade"],
        },
    }


def buscar_livro(conn, livro_id):
    return conn.execute(SELECT_LIVROS + " WHERE l.id = ?", (livro_id,)).fetchone()


def validar_livro(conn, dados):
    """Retorna mensagem de erro (str) ou None se os dados forem válidos."""
    if not texto_valido(dados.get("titulo")):
        return "O campo 'titulo' é obrigatório."
    ano = dados.get("ano")
    if ano is not None and not inteiro_valido(ano):
        return "O campo 'ano' deve ser um número inteiro."
    autor_id = dados.get("autor_id")
    if autor_id is None:
        return "O campo 'autor_id' é obrigatório."
    if not inteiro_valido(autor_id):
        return "O campo 'autor_id' deve ser um número inteiro."
    if conn.execute("SELECT 1 FROM autores WHERE id = ?", (autor_id,)).fetchone() is None:
        return "O autor informado não existe."
    return None


@livros_bp.route("", methods=["GET"])
def listar():
    with get_connection() as conn:
        linhas = conn.execute(SELECT_LIVROS + " ORDER BY l.id").fetchall()
    return sucesso([formatar(l) for l in linhas])


@livros_bp.route("/<int:livro_id>", methods=["GET"])
def consultar(livro_id):
    with get_connection() as conn:
        livro = buscar_livro(conn, livro_id)
    if livro is None:
        return erro("Livro não encontrado.", 404)
    return sucesso(formatar(livro))


@livros_bp.route("", methods=["POST"])
@admin_required
def cadastrar():
    dados = request.get_json(silent=True) or {}
    with get_connection() as conn:
        problema = validar_livro(conn, dados)
        if problema:
            return erro(problema, 400)
        cursor = conn.execute(
            "INSERT INTO livros (titulo, ano, autor_id) VALUES (?, ?, ?)",
            (dados["titulo"].strip(), dados.get("ano"), dados["autor_id"]),
        )
        livro = buscar_livro(conn, cursor.lastrowid)
    return sucesso(formatar(livro), "Livro cadastrado com sucesso.", 201)


@livros_bp.route("/<int:livro_id>", methods=["PUT"])
@admin_required
def atualizar(livro_id):
    dados = request.get_json(silent=True) or {}
    with get_connection() as conn:
        if buscar_livro(conn, livro_id) is None:
            return erro("Livro não encontrado.", 404)
        problema = validar_livro(conn, dados)
        if problema:
            return erro(problema, 400)
        conn.execute(
            "UPDATE livros SET titulo = ?, ano = ?, autor_id = ? WHERE id = ?",
            (dados["titulo"].strip(), dados.get("ano"), dados["autor_id"], livro_id),
        )
        livro = buscar_livro(conn, livro_id)
    return sucesso(formatar(livro), "Livro atualizado com sucesso.")


@livros_bp.route("/<int:livro_id>", methods=["DELETE"])
@admin_required
def excluir(livro_id):
    with get_connection() as conn:
        if buscar_livro(conn, livro_id) is None:
            return erro("Livro não encontrado.", 404)
        conn.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
    return sucesso(mensagem="Livro excluído com sucesso.")
