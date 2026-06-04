# Librerias a usar en el modulo
from flask import request,render_template,redirect,url_for,Blueprint, flash
from flask_login import login_required, current_user

# Referencia a la base de datos
from blueprintapp.app import db
# Modelos con los que interactura el modulo
from blueprintapp.tareas.models import Tarea

bp_tarea = Blueprint('bp_tarea',__name__,template_folder='templates')

@bp_tarea.route("/")
@login_required  
def index():
    tareas = Tarea.query.all()
    return render_template('tareas/index.html',tareas=tareas)

@bp_tarea.route("/create",methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('tareas/create.html')
    elif request.method == 'POST':
        descripcion = request.form.get('descripcion')
        completado = True if 'completado' in request.form.keys() else False
        # Crear un objeto miembro
        tarea = Tarea(descripcion=descripcion,completado=completado)
        # Insertar en la bd a traves del ORM
        db.session.add(tarea)
        db.session.commit()
        # Redireccion al listado de miembros
        return redirect(url_for('bp_tarea.index'))
        
        
@bp_tarea.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    tarea = Tarea.query.get_or_404(id)
    
    if request.method == 'POST':
        tarea.descripcion = request.form.get('descripcion')
        tarea.completado = 'completado' in request.form.keys()
        db.session.commit()
        flash('Tarea actualizada correctamente', 'success')
        return redirect(url_for('bp_tarea.index'))
    
    return render_template('tareas/update.html', tarea=tarea)

@bp_tarea.route("/delete/<int:id>", methods=['POST'])
def delete(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    flash('Tarea eliminada correctamente', 'warning')
    return redirect(url_for('bp_tarea.index'))