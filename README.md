# AI/ML-Based Sentiment Analysis

A web-based sentiment analysis application that uses a trained Machine Learning model to classify review text. Users enter a review in the web interface, and the Flask API processes the text and returns a sentiment prediction with a confidence value.

## Project Overview

The application combines:
- **Frontend:** HTML, CSS and JavaScript
- **Backend:** Python and Flask
- **Machine Learning:** A saved model and text vectorizer loaded with Joblib
- **Dataset:** CSV file containing review text and sentiment labels
- **Interface:** Review input, prediction display, confidence indicator, sentiment counts, chart and recent-prediction history

> **Current implementation note:** The Flask API currently returns **Positive** or **Negative**. Although the original proposal mentions Positive, Negative and Neutral, three-class prediction is not yet implemented in `backend/app.py`.

## Repository Structure

```text
Sentiment---Analysis/
├── backend/
│   └── app.py
├── dataset/
│   └── reviews.csv
├── docs/
│   └── PROJECT_PROPOSAL.md
├── frontend/
│   └── index.html
├── ml/
│   ├── model.pkl
│   ├── vectorizer.pkl
│   └── sentimen_analysis.ipynb
└── README.md
```

## How It Works

1. The user enters a review in the web interface.
2. The frontend sends the review as JSON to the Flask API.
3. The backend normalizes the text using its cleaning function.
4. The saved vectorizer transforms the text into numerical features.
5. The trained model predicts the sentiment.
6. The API returns the sentiment and confidence value as JSON.
7. The frontend displays the prediction and updates its session statistics and history.

## Technology Stack

| Area | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask, Flask-CORS |
| Machine Learning | Scikit-learn, Joblib |
| Data handling / analysis | Pandas, NumPy, Matplotlib |
| Model artifacts | `model.pkl`, `vectorizer.pkl` |

The project proposal identifies **Logistic Regression** as the classification algorithm. See [Project Proposal](docs/PROJECT_PROPOSAL.md).

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Dhanaprasath-dotcom/Sentiment---Analysis.git
cd Sentiment---Analysis
```

### 2. Create and activate a virtual environment

**Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install the backend dependencies

```bash
python -m pip install Flask flask-cors joblib scikit-learn pandas numpy matplotlib
```

**Important:** The installed Scikit-learn version must be compatible with the version used when `ml/model.pkl` and `ml/vectorizer.pkl` were created. If loading the model fails, check the training environment and use the matching package versions.

### 4. Start the Flask API

Run from the repository root:

```bash
python backend/app.py
```

The API runs locally at:

`http://127.0.0.1:5000`

### 5. Open the frontend

Open `frontend/index.html` in a browser while the Flask API is running. The page sends prediction requests to the local API at `http://127.0.0.1:5000/predict`.

## API Reference

### Health check

**GET** `/`

Example response:

```json
{
  "message": "Sentiment Analysis API Running Successfully"
}
```

### Predict sentiment

**POST** `/predict`

Request body:

```json
{
  "review": "The product is excellent and I am very happy with it."
}
```

The API returns a JSON response containing:
- `sentiment`: predicted Positive or Negative label
- `confidence`: confidence value returned by the model
- `positive_words` and `negative_words`
- `emotional_tone`
- `recommendation`

An empty review returns HTTP **400** with an error message. Unexpected server-side errors return HTTP **500**.

## Model and Dataset

- Dataset file: `dataset/reviews.csv`
- Model file: `ml/model.pkl`
- Vectorizer file: `ml/vectorizer.pkl`
- Training / analysis notebook: `ml/sentimen_analysis.ipynb`

The CSV contains review text and sentiment labels. The saved model and vectorizer are loaded by the Flask backend at startup.

## Current Limitations

- The current API implementation supports Positive and Negative predictions; Neutral classification needs to be implemented in the model/API mapping.
- The frontend includes a local demo fallback if the Flask API cannot be reached. In that case, the displayed result is a simulated lexicon-based estimate, not a prediction from the trained model.
- The API currently returns empty arrays for positive and negative keywords.
- The model artifacts may require the same Scikit-learn version used during training.

## Future Improvements

- Add and test true three-class sentiment classification, including Neutral.
- Add automated tests for text preprocessing and API responses.
- Report model evaluation metrics such as accuracy, precision, recall and F1-score.
- Improve keyword extraction and explainability.
- Add multilingual and aspect-based sentiment analysis.
- Add deployment configuration and a pinned `requirements.txt`.

## Contributing

Contributions and suggestions are welcome. For substantial changes, please open an issue first to discuss what you would like to improve.

## License

No license has been specified for this repository yet. All rights are reserved by default unless a license is added.
