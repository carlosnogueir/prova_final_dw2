# Controller de PAGINAS - todas as rotas daqui respondem HTML ou
# redirecionamento.

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask import session
from models.minicurso import Minicurso
from dao.minicurso_dao import MinicursoDAO

minicurso_bp = Blueprint("minicurso", __name__)


# Protege todas as paginas deste Blueprint em um unico ponto.
@minicurso_bp.before_request
def exigir_login():
    if not session.get("usuario_id"):
        return redirect(url_for("auth.login"))


# Listagem (GET) e cadastro (POST) na mesma rota
@minicurso_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        minicurso = Minicurso(
            titulo=request.form["titulo"],
            carga_horaria=request.form["carga_horaria"],
            inscritos=request.form["inscritos"]
        )
        MinicursoDAO.salvar(minicurso)
        flash("Minicurso cadastrado.")
        return redirect(url_for("minicurso.index"))

    # Conta somente quando a listagem for aberta pela tela.
    session["aberturas"] = session.get("aberturas", 0) + 1

    return render_template("index.html", minicursos=MinicursoDAO.listar())


# Edicao - GET mostra o formulario preenchido
@minicurso_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    minicurso = MinicursoDAO.buscar_por_id(id)

    if request.method == "POST":
        MinicursoDAO.atualizar(
            minicurso,
            request.form["titulo"],
            request.form["carga_horaria"],
            request.form["inscritos"]
        )
        flash("Minicurso atualizado.")
        return redirect(url_for("minicurso.index"))

    return render_template("editar.html", minicurso=minicurso)


# Exclusao
@minicurso_bp.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    minicurso = MinicursoDAO.buscar_por_id(id)
    if minicurso is None:
        abort(404)

    if session.get("usuario_papel") != "coordenacao":
        abort(403)

    MinicursoDAO.excluir(minicurso)
    flash("Minicurso excluido.")
    return redirect(url_for("minicurso.index"))
