from blueprintapp.app import db
from flask_login import UserMixin


class Miembro(UserMixin,db.Model):
    __tablename__ = "miembros"
    
    id = db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String,nullable=False)
    email = db.Column(db.String,nullable=False)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)

    # Relación con tareas (opcional)
    tareas = db.relationship('Tarea', backref='responsable', lazy=True)
    
    
    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"