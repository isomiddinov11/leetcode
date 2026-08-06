from flask import Flask, jsonify, request
import joblib
import pandas as pd

app = Flask(__name__)

car_model = joblib.load('mashina_modeli_pkl')
scaler = joblib.load('scaler2.pkl')

ustunlar_tartibi = [
    'car_age', 'mileage', 'engine_size', 
    'fuel_type_Diesel', 'fuel_type_Petrol',
    'transmission'
]

def mashina_narxini_bashorat_qil(car_age, mileage, engine_size, fuel_type, transmission, model, scaler, ustunlar):
    # Kiritilgan ma'lumotlarni DataFrame shakliga keltirish
    yangi_mashina = pd.DataFrame([{
        'year': car_age,
        'mileage': mileage,
        'engine_size': engine_size,
        'fuel_type_Diesel': 1 if fuel_type == 'Diesel' else 0,
        'fuel_type_Petrol': 1 if fuel_type == 'Petrol' else 0,
        'fuel_type_CNG': 1 if fuel_type == 'CNG' else 0,
        'transmission_Manual': 1 if transmission == 'Manual' else 0,
    }])

    yangi_mashina[['year', 'mileage', 'engine_size']] = scaler.transform(
        yangi_mashina[['year', 'mileage', 'engine_size']]
    )

    yangi_mashina = yangi_mashina[ustunlar]

    
    natija = model.predict(yangi_mashina)
    return natija[0]


@app.route('/')
def home():
    return "Car Price Prediction API"


@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'GET':
        return "Use a POST request with JSON data."

    data = request.get_json()

    natija = mashina_narxini_bashorat_qil(
        year=data['year'],
        mileage=data['mileage'],
        engine_size=data['engine_size'],
        fuel_type=data['fuel_type'],
        transmission=data['transmission'],
        model=car_model,
        scaler=scaler,
        ustunlar=ustunlar_tartibi
    )

    return jsonify({"car_price": float(natija)})


if __name__ == "__main__":
    app.run(debug=True)