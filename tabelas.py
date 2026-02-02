from app import app
from config import db
import models  # 👈 ISSO É O PULO DO GATO

with app.app_context():
    print(db.metadata.tables.keys())