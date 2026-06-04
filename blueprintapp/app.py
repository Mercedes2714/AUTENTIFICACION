from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui-cambia-esta-clave'
    app.config['LOGIN_VIEW'] = 'bp_auth.login'  # Redireccionar al login
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    
    # Configurar LoginManager
    from blueprintapp.miembros.models import Miembro
    
    @login_manager.user_loader
    def load_user(user_id):
        return Miembro.query.get(int(user_id))
    
    # Importación de blueprints
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.auth.routes import bp_auth 
    
    # Registrar blueprints
    app.register_blueprint(bp_auth, url_prefix="/auth")
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_core, url_prefix="/")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")
    
    return app