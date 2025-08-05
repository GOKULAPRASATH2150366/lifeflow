from flask import Blueprint, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from app import app

db = SQLAlchemy(app)

class Grocery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    purchased = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

groceries_api = Blueprint('groceries_api', __name__)

@groceries_api.route('/api/groceries', methods=['GET'])
def get_groceries():
    groceries = Grocery.query.all()
    return jsonify([{'id': g.id, 'name': g.name, 'purchased': g.purchased, 'created_at': g.created_at.isoformat()} for g in groceries])

@groceries_api.route('/api/groceries', methods=['POST'])
def add_grocery():
    data = request.json
    grocery = Grocery(name=data['name'])
    db.session.add(grocery)
    db.session.commit()
    return jsonify({'id': grocery.id, 'name': grocery.name, 'purchased': grocery.purchased, 'created_at': grocery.created_at.isoformat()}), 201

@groceries_api.route('/api/groceries/<int:grocery_id>', methods=['PUT'])
def mark_purchased(grocery_id):
    grocery = Grocery.query.get_or_404(grocery_id)
    grocery.purchased = True
    db.session.commit()
    return jsonify({'id': grocery.id, 'name': grocery.name, 'purchased': grocery.purchased, 'created_at': grocery.created_at.isoformat()})

@groceries_api.route('/api/groceries/<int:grocery_id>', methods=['DELETE'])
def delete_grocery(grocery_id):
    grocery = Grocery.query.get_or_404(grocery_id)
    db.session.delete(grocery)
    db.session.commit()
    return '', 204
