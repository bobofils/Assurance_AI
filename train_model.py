from sklearn.ensemble import RandomForestClassifier
import numpy as np
import joblib
import os

# =========================
# 📦 DONNÉES SIMULÉES ASSURANCE
# =========================
# [âge, revenu, couverture]
X = np.array([
    [25, 200000, 1000000],
    [35, 500000, 3000000],
    [45, 800000, 5000000],
    [60, 300000, 2000000],
    [70, 150000, 1000000],
    [30, 400000, 2500000],
    [50, 700000, 6000000],
    [40, 600000, 4000000]
])

# 0 = risqué, 1 = acceptable
y = np.array([1, 1, 1, 0, 0, 1, 1, 1])

# =========================
# 🧠 MODÈLE IA
# =========================
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# =========================
# 💾 SAUVEGARDE
# =========================
joblib.dump(model, "model.pkl")

print("✅ Modèle assurance créé avec succès !")