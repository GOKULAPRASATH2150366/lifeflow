from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from enum import Enum
from app import app

db = SQLAlchemy(app)

class PriorityEnum(Enum):
    low = 'low'
    medium = 'medium'
    high = 'high'

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    priority = db.Column(db.Enum(PriorityEnum), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'duration_minutes': self.duration_minutes,
            'priority': self.priority.value,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }
