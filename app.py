import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from database import db
from flask_login import LoginManager, current_user, login_required, login_user, logout_user
import bcrypt

from models.user import User
from models.meal import Meal

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('APP_SECRET')
app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql+psycopg2://{os.getenv("DB_USER")}:{os.getenv("DB_PASS")}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)


@app.route('/is-live', methods=['GET'])
def is_live():
    return jsonify({"message": "API is live!"})


@app.route('/login', methods=['POST'])
def login():
    data = request.json

    if not "username" in data:
        return jsonify({"message": "Favor informar o campo 'username'"}), 400

    if not "password" in data:
        return jsonify({"message": "Favor informar o campo 'password'"}), 400

    username = data['username']
    password = data['password']

    user = User.query.filter_by(username=username).first()

    if user and bcrypt.checkpw(str.encode(password), str.encode(user.password)):
        login_user(user)
        return jsonify({"message": "Usuário autenticado com sucesso!"})

    return jsonify({"message": "Credenciais invalidas"}), 400


if __name__ == '__main__':

    app.run(debug=True, port=5000)
