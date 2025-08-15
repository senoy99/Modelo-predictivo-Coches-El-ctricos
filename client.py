import requests

# URL de tu API
url = "http://127.0.0.1:5000/predict"

print("🚗 Calculadora de Precio Estimado de Coche Eléctrico")
print("Introduce los datos del vehículo:\n")

# Solicitar datos al usuario
bateria = float(input("🔋 Capacidad de batería (kWh): "))
autonomia = float(input("📏 Autonomía estimada (km): "))
eficiencia = float(input("⚡ Eficiencia (Wh/km): "))

# Crear el diccionario con los datos
datos = {
    "bateria_kWh": bateria,
    "autonomia_km": autonomia,
    "eficiencia_Whkm": eficiencia
}

# Enviar petición POST
try:
    respuesta = requests.post(url, json=datos)
    respuesta.raise_for_status()
    resultado = respuesta.json()

    print("\n💰 Precio estimado:", round(resultado["precio_estimado"], 2), "€")
except requests.exceptions.RequestException as e:
    print("❌ Error al conectar con la API:", e)
except Exception as e:
    print("⚠️ Error inesperado:", e)
