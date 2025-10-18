from flask import Flask, request, jsonify
from datetime import datetime

from models.meal import Meal
from database import db

app = Flask(__name__)
app.config["SECRET_KEY"] = 'my_secret_key'
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///database.db'

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/meals', methods=['POST'])
def create_meal():
    data = request.json
    name = data.get('name')
    description = data.get('description')

    if name and description:
        current_datetime = datetime.now()
        datetime_formatted = current_datetime.strftime("%d/%m/%Y %H:%M:%S")

        meal = Meal(name=name, description=description, datetime=datetime_formatted, is_within_diet=False)
        db.session.add(meal)
        db.session.commit()
        return jsonify({"message": "Refeição cadastrada com sucesso!"})
    
    return jsonify({"message": "Não foi possível cadastrar refeição!"}), 400

@app.route('/meals/<int:id_meal>', methods=['GET'])
def get_meal(id_meal):
    meal = Meal.query.get(id_meal)

    if meal:
        return {
            "id": meal.id,
            "name": meal.name,
            "description": meal.description,
            "datetime": meal.datetime,
            "is_within_diet": meal.is_within_diet
        }
    
    return jsonify({"message": "Refeição não encontrada"}), 404
    
@app.route('/meals/<int:id_meal>', methods=['PUT'])
def update_meal(id_meal):
    data = request.json
    meal = Meal.query.get(id_meal)

    new_name = data.get('name')
    new_description = data.get('description')
    is_within_diet = data.get('is_within_diet')

    if meal and new_name and new_description and isinstance(is_within_diet, bool):
        current_datetime = datetime.now()
        datetime_formatted = current_datetime.strftime("%d/%m/%Y %H:%M:%S")

        meal.name = new_name
        meal.description = new_description
        meal.datetime = datetime_formatted
        meal.is_within_diet = is_within_diet

        db.session.commit()
        return jsonify({"message": "Refeição atualizada com sucesso!"})

    return jsonify({"message": "Refeição não encontrada"}), 404

@app.route('/meals/<int:id_meal>', methods=['DELETE'])
def delete_meal(id_meal):
    meal = Meal.query.get(id_meal)

    if meal:
        db.session.delete(meal)

        db.session.commit()
        return jsonify({"message": "Refeição deletada com sucesso!"})

    return jsonify({"message": "Refeição não encontrada"}), 404

@app.route('/meals', methods=['GET'])
def get_all_meals():
    meals = Meal.query.all()

    if len(meals) == 0:
        return jsonify({"message": "Você ainda não possui refeições cadastradas!"}), 400

    result = []
    for meal in meals:
        result.append({
            "id": meal.id,
            "name": meal.name,
            "description": meal.description,
            "datetime": meal.datetime,
            "is_within_diet": meal.is_within_diet
        })
    
    return result

if __name__ == '__main__':
    app.run(debug=False)