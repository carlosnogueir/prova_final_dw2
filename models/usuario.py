# Model - entidade Usuario.

from extensions import db


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    senha_hash = db.Column(db.String(255), nullable=False)

    # Papel da conta: "coordenacao" ou "comum". E o que distingue quem pode
    # excluir registros de quem apenas consulta e cadastra.
    papel = db.Column(db.String(20), nullable=False, default="comum")
