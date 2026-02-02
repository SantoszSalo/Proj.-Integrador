from main import app
from config import db
from models import Usuario

with app.app_context():
    u1 = Usuario(matricula="20231074010005", nome="Salomão Santos", senha="salo123", tipo="aluno")
    u2 = Usuario(matricula="20231074010006", nome="Igor Lobato", senha="igor123", tipo="aluno")

    db.session.add_all([u1, u2])
    db.session.commit()

    print("Usuários criados!")