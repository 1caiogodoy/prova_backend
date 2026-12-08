# Autor: Caio de Godoy Araújo
"""Camada de acesso ao banco SQLite: conexão, criação das tabelas e usuário admin inicial."""
import sqlite3
from pathlib import Path

from werkzeug.security import generate_password_hash

DB_PATH = Path(__file__).resolve().parent / "biblioteca.db"

# Administrador criado automaticamente (necessário para os testes 14 e 15)
ADMIN_NOME = "Administrador"
ADMIN_EMAIL = "admin@biblioteca.com"
ADMIN_SENHA = "admin123"


def get_connection():
    """Abre uma conexão com linhas acessíveis por nome (row['campo']) e chaves estrangeiras ativas."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite não valida FOREIGN KEY sem isso
    return conn


def init_db():
    """Cria as tabelas (se não existirem) e o administrador padrão."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS autores (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                nome          TEXT NOT NULL,
                nacionalidade TEXT
            );

            CREATE TABLE IF NOT EXISTS livros (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo   TEXT NOT NULL,
                ano      INTEGER,
                autor_id INTEGER NOT NULL,
                FOREIGN KEY (autor_id) REFERENCES autores (id)
            );

            CREATE TABLE IF NOT EXISTS usuarios (
                id     INTEGER PRIMARY KEY AUTOINCREMENT,
                nome   TEXT NOT NULL,
                email  TEXT UNIQUE NOT NULL,
                senha  TEXT NOT NULL,
                perfil TEXT NOT NULL DEFAULT 'usuario'
                       CHECK (perfil IN ('usuario', 'administrador'))
            );
            """
        )
        existe = conn.execute(
            "SELECT 1 FROM usuarios WHERE email = ?", (ADMIN_EMAIL,)
        ).fetchone()
        if not existe:
            conn.execute(
                "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (?, ?, ?, 'administrador')",
                (ADMIN_NOME, ADMIN_EMAIL, generate_password_hash(ADMIN_SENHA)),
            )
