async function enviarDatos() {
  const datos = {
    bateria_kWh: parseFloat(document.getElementById('bateria').value),
    autonomia_km: parseFloat(document.getElementById('autonomia').value),
    eficiencia_Whkm: parseFloat(document.getElementById('eficiencia').value)
  };

  if (isNaN(datos.bateria_kWh) || isNaN(datos.autonomia_km) || isNaN(datos.eficiencia_Whkm)) {
    document.getElementById("resultado").innerText = "⚠️ Por favor, completa todos los campos correctamente.";
    return;
  }

  try {
    const res = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos)
    });

    console.log("Respuesta bruta:", res); // <--- Añade esto

    const resultado = await res.json();
    if (resultado.precio_estimado) {
      document.getElementById("resultado").innerText = `💰 Precio estimado: ${resultado.precio_estimado.toFixed(2)} €`;
    } else {
      document.getElementById("resultado").innerText = "⚠️ No se pudo obtener el precio.";
    }
  } catch (error) {
    console.error("Error capturado:", error); // <--- Y esto
    document.getElementById("resultado").innerText = "❌ Error al conectar con la API.";
  }
}
