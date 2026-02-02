from flask import Flask
from config import db

app = Flask(__name__)

app.secret_key = "SaloLindo"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///usuarios.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)