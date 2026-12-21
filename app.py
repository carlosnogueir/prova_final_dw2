# Sistema de Minicursos - Avaliacao Final de DW2 (versao R)
#
# Este sistema JA EXECUTA. Leia o README.md: ele traz as regras da prova e
# os itens numerados que voce deve resolver.
#
# Como executar (na raiz do projeto, com o venv ativo):
#     python app.py

from flask import Flask
from werkzeug.security import generate_password_hash
from extensions import db
from controllers.minicurso_controller import minicurso_bp
from controllers.auth_controller import auth_bp
from controllers.api_controller import api_bp
from models.usuario import Usuario
from models.minicurso import Minicurso
from dao.usuario_dao import UsuarioDAO

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///reconsideracao.db"
app.secret_key = "dw2-reconsideracao"

db.init_app(app)

# Tres Blueprints, tres papeis:
#   minicurso_bp  -> paginas
#   auth_bp  -> entrada, cadastro de conta e saida
#   api_bp   -> dados em JSON
app.register_blueprint(minicurso_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(api_bp)

app.app_context().push()


# Cria as tabelas e, se o banco estiver vazio, a conta inicial e alguns
# registros de exemplo. NAO ALTERE esta funcao.
def preparar_banco():
    db.create_all()

    if UsuarioDAO.contar() == 0:
        db.session.add(Usuario(
            nome="Coordenacao",
            email="coordenacao@fatec.local",
            senha_hash=generate_password_hash("prova123"),
            papel="coordenacao"
        ))

        db.session.add(Usuario(
            nome="Secretaria",
            email="secretaria@fatec.local",
            senha_hash=generate_password_hash("prova123"),
            papel="comum"
        ))
        db.session.add(Minicurso(titulo="Python para dados", carga_horaria="8 horas", inscritos=18))
        db.session.add(Minicurso(titulo="Flask em um dia", carga_horaria="6 horas", inscritos=25))
        db.session.add(Minicurso(titulo="Jinja na pratica", carga_horaria="4 horas", inscritos=12))
        db.session.commit()


if __name__ == "__main__":
    preparar_banco()
    app.run(debug=True)
