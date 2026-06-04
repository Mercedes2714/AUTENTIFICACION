from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from blueprintapp.app import db, bcrypt
from blueprintapp.miembros.models import Miembro

bp_auth = Blueprint('bp_auth', __name__, template_folder='templates')

@bp_auth.route("/registro", methods=['GET', 'POST'])
def registro():
    if request.method == 'GET':
        return render_template('auth/registro.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validaciones
        if password != confirm_password:
            flash('Las contraseñas no coinciden', 'danger')
            return redirect(url_for('bp_auth.registro'))
        
        # Verificar si el email o username ya existen
        if Miembro.query.filter_by(email=email).first():
            flash('El email ya está registrado', 'danger')
            return redirect(url_for('bp_auth.registro'))
        
        if Miembro.query.filter_by(username=username).first():
            flash('El nombre de usuario ya existe', 'danger')
            return redirect(url_for('bp_auth.registro'))
        
        # Hashear contraseña
        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        
        # Crear nuevo miembro
        nuevo_miembro = Miembro(
            nombre=nombre,
            email=email,
            username=username,
            password=password_hash
        )
        
        db.session.add(nuevo_miembro)
        db.session.commit()
        
        flash('Registro exitoso. Por favor inicia sesión', 'success')
        return redirect(url_for('bp_auth.login'))

@bp_auth.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('auth/login.html')
    elif request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Buscar usuario por username o email
        miembro = Miembro.query.filter(
            (Miembro.username == username) | (Miembro.email == username)
        ).first()
        
        if miembro and bcrypt.check_password_hash(miembro.password, password):
            login_user(miembro)
            flash(f'Bienvenido {miembro.nombre}', 'success')
            next_page = request.args.get('next')
            return redirect(next_page if next_page else url_for('bp_core.index'))
        else:
            flash('Usuario o contraseña incorrectos', 'danger')
            return redirect(url_for('bp_auth.login'))

@bp_auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión correctamente', 'info')
    return redirect(url_for('bp_core.index'))

@bp_auth.route("/perfil")
@login_required
def perfil():
    return render_template('auth/perfil.html', miembro=current_user)