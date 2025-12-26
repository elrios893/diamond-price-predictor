from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import pandas as pd
import json

app = Flask(__name__)

# Cargar modelo y preprocesamiento
model = joblib.load('best_gbr_model.pkl')
scaler = joblib.load('scaler.pkl')
scaler_price = joblib.load('scaler_price.pkl')

with open('categorical_columns.json') as f:
    categorical_columns = json.load(f)
with open('numerical_columns.json') as f:
    numerical_columns = json.load(f)
if 'price' in numerical_columns:
    numerical_columns.remove('price')

original_categorical_columns = ['cut', 'color', 'clarity']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict_form', methods=['POST'])
def predict_form():
    try:
        # Capturar datos del formulario
        data = {
            "carat": float(request.form['carat']),
            "depth": float(request.form['depth']),
            "table": float(request.form['table']),
            "x": float(request.form['x']),
            "y": float(request.form['y']),
            "z": float(request.form['z']),
            "cut": request.form['cut'],
            "color": request.form['color'],
            "clarity": request.form['clarity']
        }

        df_input = pd.DataFrame([data])

        # Preprocesamiento numérico
        df_num = df_input[numerical_columns]
        df_num_scaled = scaler.transform(df_num)
        df_num_scaled = pd.DataFrame(df_num_scaled, columns=numerical_columns)

        # One-hot encoding de las columnas categóricas originales
        df_cat = pd.get_dummies(df_input[original_categorical_columns])
        for col in categorical_columns:
            if col not in df_cat.columns:
                df_cat[col] = 0
        df_cat = df_cat.reindex(columns=categorical_columns, fill_value=0)

        # Concatenar todo
        df_final = pd.concat([df_num, df_cat], axis=1)

        # Predicción
        log_price_scaled = model.predict(df_final)
        log_price_unscaled = scaler_price.inverse_transform(log_price_scaled.reshape(-1, 1)).flatten()
        predictions = np.expm1(log_price_unscaled)

        return render_template('index.html', prediction_text=f'💎 Precio estimado: ${predictions[0]:,.2f}')

    except Exception as e:
        return render_template('index.html', prediction_text=f'Error: {str(e)}')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
