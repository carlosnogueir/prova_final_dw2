# Controller da API - as rotas daqui respondem DADOS em JSON.
#
#   Metodo   Endereco                 O que faz       Sucesso   Recusas
#   GET      /api/minicursos            lista todos     200       401
#   GET      /api/minicursos/<id>       devolve um      200       401 404   <- ITEM 7
#   DELETE   /api/minicursos/<id>       remove          204       401 404   <- ITEM 9
#
# Toda recusa tem o mesmo formato: {"erro": "mensagem"}.

from flask import Blueprint, request, session, jsonify
from models.minicurso import Minicurso
from dao.minicurso_dao import MinicursoDAO

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.before_request
def exigir_login():
    if not session.get("usuario_id"):
        return jsonify({"erro": "Autenticacao necessaria."}), 401


@api_bp.route("/minicursos", methods=["GET"])
def listar():
    lista = []

    for minicurso in MinicursoDAO.listar():
        lista.append(minicurso.para_dicionario())

    return jsonify(lista)


# ===== ITEM 7 ========================================================
@api_bp.route("/minicursos/<int:id>", methods=["GET"])
def buscar(id):
    minicurso = MinicursoDAO.buscar_por_id(id)
    if minicurso is None:
        return jsonify({"erro": "Minicurso nao encontrado."}), 404

    return jsonify(minicurso.para_dicionario())


# ===== ITEM 9 ========================================================
@api_bp.route("/minicursos/<int:id>", methods=["DELETE"])
def excluir(id):
    minicurso = MinicursoDAO.buscar_por_id(id)
    if minicurso is None:
        return jsonify({"erro": "Minicurso nao encontrado."}), 404

    MinicursoDAO.excluir(minicurso)
    return "", 204
