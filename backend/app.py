from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
from feature_extraction import extract_features

app = Flask(__name__)
CORS(app)

# Load trained model
with open("phishing_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "URL not provided"}), 400

    url = data["url"]

    features = extract_features(url)
    prediction = model.predict([features])[0]

    result = "Phishing 🚨" if prediction == 1 else "Safe ✅"

    return jsonify({
        "url": url,
        "prediction": result
    })

if __name__ == "__main__":
    app.run(debug=True)