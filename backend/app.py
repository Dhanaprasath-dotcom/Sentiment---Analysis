from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re
import os

app = Flask(__name__)
CORS(app)

# =========================
# Load Model and Vectorizer
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "..", "ml", "model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "..", "ml", "vectorizer.pkl")

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

# =========================
# Text Cleaning Function
# =========================

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# =========================
# Home Route
# =========================

@app.route('/')
def home():
    return jsonify({
        "message": "Sentiment Analysis API Running Successfully"
    })

# =========================
# Prediction Route
# =========================

@app.route('/predict', methods=['POST'])
def predict():

    try:

        data = request.get_json()

        review = data.get("review", "")

        if review == "":
            return jsonify({
                "error": "Review text is required"
            }), 400

        # Clean review
        cleaned_review = clean_text(review)

        # Convert to vector
        review_vector = vectorizer.transform([cleaned_review])

        # Prediction
        prediction = model.predict(review_vector)[0]

        # Probability
        try:
            probability = model.predict_proba(review_vector)
            confidence = round(float(max(probability[0])) * 100, 2)
        except:
            confidence = 90.0

        # Handle both string labels and numeric labels
        if str(prediction).lower() == "positive" or prediction == 1:
            sentiment = "Positive"
            emotional_tone = "Happy"
            recommendation = "The review expresses a positive opinion."
        else:
            sentiment = "Negative"
            emotional_tone = "Unhappy"
            recommendation = "The review expresses a negative opinion."

        return jsonify({
            "sentiment": sentiment,
            "confidence": confidence,
            "positive_words": [],
            "negative_words": [],
            "emotional_tone": emotional_tone,
            "recommendation": recommendation
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

# =========================
# Run Server
# =========================

if __name__ == '__main__':
    app.run(debug=True, port=5000)