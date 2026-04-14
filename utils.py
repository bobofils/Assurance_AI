import numpy as np
import joblib
import os

# =========================
# 📦 CHARGER MODÈLE
# =========================
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
    return joblib.load(model_path)


# =========================
# 🧠 PRÉPARATION INPUT
# =========================
def preprocess_input(age, income, coverage):
    return np.array([[age, income, coverage]])


# =========================
# 🔮 PRÉDICTION
# =========================
def predict_risk(model, data):
    prediction = model.predict(data)[0]
    proba = model.predict_proba(data)[0][1]
    return prediction, proba