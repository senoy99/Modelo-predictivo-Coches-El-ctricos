from flask import Flask, request, jsonify
from flask_cors import CORS  # 👈 Importar CORS correctamente
import tensorflow as tf
import numpy as np
import joblib

# Crear la app Flask
app = Flask(__name__)
CORS(app)  # 👈 Activar CORS justo después de crear la app

# Cargar modelo y scaler (solo una vez, al arrancar)
model = tf.keras.models.load_model("model.keras")
scaler = joblib.load("model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Recoger datos del JSON recibido
        data = request.get_json(force=True)

        # Validar campos necesarios
        required_fields = ["bateria_kWh", "autonomia_km", "eficiencia_Whkm"]
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Faltan campos necesarios en el JSON"}), 400

        # Extraer y convertir los valores
        bateria = float(data["bateria_kWh"])
        autonomia = float(data["autonomia_km"])
        eficiencia = float(data["eficiencia_Whkm"])

        # Crear entrada como array y escalarla
        entrada = np.array([[bateria, autonomia, eficiencia]], dtype=np.float64)
        entrada_scaled = scaler.transform(entrada)

        # Realizar predicción
        pred = model.predict(entrada_scaled)
        precio_estimado = round(float(pred[0][0]), 2)

        # Devolver resultado
        return jsonify({"precio_estimado": precio_estimado})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
