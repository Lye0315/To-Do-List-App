from flask import render_template, request, redirect, url_for
from flask_login import login_required, current_user
from . import tasks
from models import Task
from extensions import db

@tasks.route('/tasks')
@login_required
def task_list():
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template('tasks.html', tasks=user_tasks)

@tasks.route('/add', methods=['POST'])
@login_required
def add_task():
    text = request.form.get('description')
    if text:
        new_task = Task(description=text, user_id=current_user.id)
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for('tasks.task_list'))

@tasks.route('/complete/<int:id>', methods=['POST'])
@login_required
def complete_task(id):
    task = Task.query.get_or_404(id)
    task.is_complete = not task.is_complete
    db.session.commit()
    return redirect(url_for('tasks.task_list'))

@tasks.route('/delete/<int:id>')
@login_required
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('tasks.task_list'))