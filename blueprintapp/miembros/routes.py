from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_required, current_user

from blueprintapp.app import db
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro', __name__, template_folder='templates')

@bp_miembro.route("/")
@login_required 
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html', miembro=miembros)

@bp_miembro.route("/create", methods=['GET', 'POST'])
@login_required 
def create():
    if request.method == 'GET':
        return render_template('miembro/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        miembro = Miembro(nombre=nombre, email=email)
        db.session.add(miembro)
        db.session.commit()
        return redirect(url_for('bp_miembro.index'))

@bp_miembro.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    miembro = Miembro.query.get_or_404(id)
    
    if request.method == 'POST':
        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        db.session.commit()
        flash('Miembro actualizado correctamente', 'success')
        return redirect(url_for('bp_miembro.index'))
    
    return render_template('miembro/update.html', miembro=miembro)

@bp_miembro.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    db.session.delete(miembro)
    db.session.commit()
    flash('Miembro eliminado correctamente', 'warning')
    return redirect(url_for('bp_miembro.index'))