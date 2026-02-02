from main import app
from config import db
from models import Usuario

with app.app_context():
    usuarios = Usuario.query.all()
    for u in usuarios:
        print(u.id, u.matricula, u.nome, u.senha)