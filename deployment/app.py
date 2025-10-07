from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model
# Make sure to update model path once you train and save a model
try:
    model = joblib.load("../models/saved_model.pkl")
except:
    model = None

@app.route("/predict", methods=["POST"])
def predict():
    if not model:
        return jsonify({"error": "Model not found. Train and save a model first."}), 400
    data = request.get_json()
    features = data.get("features")
    if not features:
        return jsonify({"error": "No features provided"}), 400
    prediction = model.predict([features])
    return jsonify({"prediction": int(prediction[0])})

if __name__ == "__main__":
    app.run(debug=True)
