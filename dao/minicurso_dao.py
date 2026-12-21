# DAO - concentra o acesso aos dados de Minicurso.

from extensions import db
from models.minicurso import Minicurso


class MinicursoDAO:

    # CREATE
    @staticmethod
    def salvar(minicurso):
        db.session.add(minicurso)
        db.session.commit()

    # READ (todos)
    @staticmethod
    def listar():
        return Minicurso.query.all()

    # READ (um) - devolve o objeto ou None
    @staticmethod
    def buscar_por_id(id):
        return Minicurso.query.get(id)

    # UPDATE
    @staticmethod
    def atualizar(minicurso, titulo, carga_horaria, inscritos):
        minicurso.titulo = titulo
        minicurso.carga_horaria = carga_horaria
        minicurso.inscritos = inscritos
        db.session.commit()

    # DELETE
    @staticmethod
    def excluir(minicurso):
        db.session.delete(minicurso)
        db.session.commit()
