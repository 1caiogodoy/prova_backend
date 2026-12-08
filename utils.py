# Autor: Caio de Godoy Araújo
"""Funções compartilhadas: respostas padronizadas, validações e proteção por perfil."""
from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt, verify_jwt_in_request


# ---------- Respostas HTTP padronizadas ----------
def sucesso(dados=None, mensagem=None, status=200):
    corpo = {"sucesso": True}
    if mensagem:
        corpo["mensagem"] = mensagem
    if dados is not None:
        corpo["dados"] = dados
    return jsonify(corpo), status


def erro(mensagem, status):
    return jsonify({"sucesso": False, "erro": mensagem}), status


# ---------- Validações ----------
def texto_valido(valor):
    """True se for uma string não vazia."""
    return isinstance(valor, str) and valor.strip() != ""


def inteiro_valido(valor):
    """True se for int (bool também é int em Python, por isso é excluído)."""
    return isinstance(valor, int) and not isinstance(valor, bool)


# ---------- Autorização por perfil ----------
def admin_required(funcao):
    """Exige JWT válido E perfil 'administrador' (o perfil vai dentro do token como claim)."""

    @wraps(funcao)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        if get_jwt().get("perfil") != "administrador":
            return erro("Acesso negado: apenas administradores.", 403)
        return funcao(*args, **kwargs)

    return wrapper
