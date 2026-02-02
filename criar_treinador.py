from main import app
from config import db
from models import Usuario

with app.app_context():
    treinador = Usuario(
        matricula="202512345",
        nome="Treinador de Vôlei",
        senha="treinador123",
        tipo="treinador"
    )

    if not Usuario.query.filter_by(matricula="202512345").first():
        db.session.add(treinador)
        db.session.commit()
        print("Treinador criado com sucesso!")
    else:
        print("Treinador já existe.")
