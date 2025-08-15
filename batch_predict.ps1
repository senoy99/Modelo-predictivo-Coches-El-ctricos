Write-Host "🔋 Lanzando pruebas de predicción..." -ForegroundColor Cyan

curl -X POST http://127.0.0.1:5000/predict -H 'Content-Type: application/json' -d '{ "bateria_kWh": 45, "autonomia_km": 310, "eficiencia_Whkm": 145 }'
Write-Host "`n------------------------------`n"

curl -X POST http://127.0.0.1:5000/predict -H 'Content-Type: application/json' -d '{ "bateria_kWh": 60, "autonomia_km": 420, "eficiencia_Whkm": 160 }'
Write-Host "`n------------------------------`n"

curl -X POST http://127.0.0.1:5000/predict -H 'Content-Type: application/json' -d '{ "bateria_kWh": 90, "autonomia_km": 510, "eficiencia_Whkm": 190 }'
Write-Host "`n------------------------------`n"

curl -X POST http://127.0.0.1:5000/predict -H 'Content-Type: application/json' -d '{ "bateria_kWh": 30, "autonomia_km": 220, "eficiencia_Whkm": 130 }'
Write-Host "`n------------------------------`n"

curl -X POST http://127.0.0.1:5000/predict -H 'Content-Type: application/json' -d '{ "bateria_kWh": 100, "autonomia_km": 620, "eficiencia_Whkm": 175 }'
Write-Host "`n✅ ¡Predicciones completas!" -ForegroundColor Green
