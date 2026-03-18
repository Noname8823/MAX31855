from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

latest_data = {
    "tempC": 0.0
}

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/data", methods=["GET"])
def get_data():
    return jsonify(latest_data)

@app.route("/temp", methods=["POST"])
def receive_temp():
    global latest_data

    data = request.get_json(force=True)
    latest_data["tempC"] = data.get("tempC", 0.0)

    print("Nhan du lieu:", latest_data, flush=True)

    return jsonify({"status": "ok", "received": latest_data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)