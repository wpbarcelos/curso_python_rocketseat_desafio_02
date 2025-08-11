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


@app.route('/logout', methods=['GET', 'POST'])
@login_required
def logout():
    logout_user()

    return jsonify({"message": "Logout realizado com sucesso!"})


# meal's route


@app.route('/meals', methods=['POST'])
@login_required
def create_meal():
    data = request.json

    if not "name" in data:
        return jsonify({"message": "Favor informar o campo 'name'."}), 400

    if not "description" in data:
        return jsonify({"message": "Favor informar a campo 'description'."}), 400

    if not "include_diet" in data:
        return jsonify({"message": "Favor informar a campo 'include_diet'."}), 400

    if not "eat_at" in data:
        return jsonify({"message": "Favor informar a campo 'eat_at'."}), 400

    try:
        meal = Meal(name=data['name'], description=data['description'],
                    eat_at=data['eat_at'],
                    include_diet=data['include_diet'])

        db.session.add(meal)
        db.session.commit()
        return jsonify({"message": "A refeição foi cadastrada com sucesso!"})
    except Exception as e:
        print(e)
        return jsonify({"message": f"Ocorreu um erro ao cadastrada refeição. {e}"}), 500


@app.route('/meals', methods=['GET'])
@login_required
def get_meals():
    page = request.args.get('page', default=1, type=int)
    per_page = request.args.get('per_page', default=15, type=int)

    data = Meal.query.paginate(per_page=per_page, page=page)

    items = [item.to_dict() for item in data.items]

    return jsonify({
        "per_page": per_page,
        "total": data.total,
        "pages": data.pages,
        "page": page,
        "items": items
    })


@app.route('/meals/<int:meal_id>', methods=['GET'])
@login_required
def get_meal(meal_id):

    meal = Meal.query.filter_by(id=meal_id).first()

    if meal is None:
        return jsonify({"message": f"Não foi encontrado a refeição com id {meal_id}."}), 404

    return jsonify({
        "data": meal.to_dict()
    })


@app.route('/meals/<int:meal_id>', methods=['PUT'])
def update_meal(meal_id):
    meal = Meal.query.filter_by(id=meal_id).first()

    data = request.json

    if meal is None:
        return jsonify({"message": f"Não foi possivel encontrar uma refeicao com id = {meal_id}"}), 404

    if "name" in data:
        meal.name = data['name']

    if "description" in data['description']:
        meal.description = data['description']

    if "eat_at" in data['eat_at']:
        meal.eat_at = data['eat_at']

    if "include_diet" in data:
        meal.include_diet = data['include_diet']

    db.session.commit()

    return jsonify({"message": "A refeição foi atualizada com sucesso!"})


@app.route('/meals/<int:meal_id>', methods=['DELETE'])
@login_required
def delete_meal(meal_id):

    meal = Meal.query.filter_by(id=meal_id).first()

    if not meal:
        return jsonify({"message": 'A refeição não foi encontrada'}), 404

    db.session.delete(meal)
    db.session.commit()

    return jsonify({"message": f"A refeição {meal_id} foi excluida com sucesso"})


if __name__ == '__main__':

    app.run(debug=True, port=5000)
