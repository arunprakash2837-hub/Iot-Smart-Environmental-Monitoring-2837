from flask import Flask, request, jsonify

app = Flask(__name__)

temperature = 0
humidity = 0

@app.route("/")
def home():
    return f"""
    <h1>IoT Smart Environmental Monitoring</h1>
    <h2>Temperature: {temperature} °C</h2>
    <h2>Humidity: {humidity} %</h2>
    """

@app.route("/update", methods=["POST"])
def update():
    global temperature, humidity

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    try:
        temperature = float(data["temperature"])
        humidity = float(data["humidity"])

        if not (-40 <= temperature <= 80 and 0 <= humidity <= 100):
            return jsonify({"error": "Invalid readings"}), 400

        return jsonify({"status": "success"})

    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid data"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)