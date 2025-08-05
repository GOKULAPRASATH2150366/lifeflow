from flask import Blueprint, request, jsonify
from models.task import Task, db
from schedule import schedule_tasks

api = Blueprint('api', __name__)

@api.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([t.to_dict() for t in tasks])

@api.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.json
    task = Task(
        title=data['title'],
        duration_minutes=data['duration_minutes'],
        priority=data['priority'],
        completed=False
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

@api.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.json
    task.completed = data.get('completed', task.completed)
    db.session.commit()
    return jsonify(task.to_dict())

@api.route('/api/schedule', methods=['POST'])
def get_schedule():
    data = request.json
    schedule = schedule_tasks(data['tasks'], data.get('start_hour', 9), data.get('end_hour', 17))
    return jsonify(schedule)
