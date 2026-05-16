import pickle
from flask import Flask, request, jsonify

class DeliveryModel:
    def predict(self, distance, weight):
        return 0.5 + (distance * 0.2) + (weight * 0.1)

app = Flask(__name__)

try:
    with open("delivery_model.pkl", "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = DeliveryModel()

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "distance" not in data or "weight" not in data:
        return jsonify({"error": "Please provide distance and weight"}), 400

    try:
        distance = float(data["distance"])
        weight = float(data["weight"])
    except (ValueError, TypeError):
        return jsonify({"error": "distance and weight must be numbers"}), 400

    estimated_time = model.predict(distance, weight)

    return jsonify({
        "estimated_delivery_time_hours": round(estimated_time, 2)
    })

if __name__ == "__main__":
    app.run(debug=False)