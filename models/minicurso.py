# Model - entidade Minicurso.

from extensions import db


class Minicurso(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    carga_horaria = db.Column(db.String(120))
    inscritos = db.Column(db.Integer)

    # O objeto se descreve como dicionario, para as rotas que respondem JSON.
    def para_dicionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "carga_horaria": self.carga_horaria,
            "inscritos": self.inscritos
        }
