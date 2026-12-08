from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

estado_carrera = {
    "tituloEvento": "Control de Carrera",
    "carreraActiva": False,
    "carreraFinalizada": False,
    "vueltaActual": 0,
    "corredores": []
}

@app.route("/api/estado", methods=["GET"])
def obtener_estado():
    return jsonify(estado_carrera)

@app.route("/api/estado", methods=["POST"])
def actualizar_estado():
    global estado_carrera
    data = request.get_json(silent=True)
    if isinstance(data, dict):
        estado_carrera = data
    return jsonify({"ok": True})

@app.route("/")
def vista_celular():
    return render_template_string(HTML_CELULAR)

HTML_CELULAR = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Carrera en Vivo</title>
<style>
  body { margin: 0; padding: 14px; background: #0a0c0f; color: #f1f5f9; font-family: sans-serif; }
  .card { background: #12161c; border: 1px solid #222934; border-left: 4px solid #e8590c; padding: 12px; margin-bottom: 12px; }
  h1 { margin: 0 0 6px 0; font-size: 1.2rem; }
  .meta { font-size: 0.9rem; color: #94a3b8; }
  table { width: 100%; border-collapse: collapse; background: #12161c; }
  th, td { padding: 10px 8px; border-bottom: 1px solid #1e2530; text-align: left; font-size: 0.92rem; }
  .num { text-align: right; font-family: monospace; }
</style>
</head>
<body>
  <div class="card">
    <h1 id="t">Control de Carrera</h1>
    <div class="meta">Vuelta: <strong id="v">0</strong> | Estado: <strong id="e">EN ESPERA</strong></div>
  </div>
  <table>
    <thead>
      <tr><th>#</th><th>Corredor</th><th>Estado</th><th class="num">Vts</th></tr>
    </thead>
    <tbody id="tb"></tbody>
  </table>
  <script>
    async function cargar() {
      try {
        const res = await fetch("/api/estado", { cache: "no-store" });
        const st = await res.json();
        document.getElementById("t").innerText = st.tituloEvento || "Control de Carrera";
        document.getElementById("v").innerText = st.vueltaActual || 0;
        document.getElementById("e").innerText = st.carreraActiva ? "EN CURSO" : (st.carreraFinalizada ? "FINALIZADA" : "EN ESPERA");
        const tb = document.getElementById("tb");
        tb.innerHTML = "";
        (st.corredores || []).forEach(c => {
          tb.innerHTML += `<tr><td>#${c.dorsal}</td><td>${c.nombre}</td><td>${String(c.estado || "").toUpperCase()}</td><td class="num">${c.vueltas || 0}</td></tr>`;
        });
      } catch (_) {}
    }
    cargar();
    setInterval(cargar, 2500);
  </script>
</body>
</html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)