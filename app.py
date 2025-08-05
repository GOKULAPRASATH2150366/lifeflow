from flask import Flask, render_template
from flask_cors import CORS
from api.tasks import api as tasks_api
from api.groceries import groceries_api
from api.auth import auth_api
from models.task import db
from models.user import db as user_db

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lifeflow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
CORS(app)
db.init_app(app)
user_db.init_app(app)

app.register_blueprint(tasks_api)
app.register_blueprint(groceries_api)
app.register_blueprint(auth_api)

@app.before_first_request
def create_tables():
    db.create_all()
    user_db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
