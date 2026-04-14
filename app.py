import streamlit as st
import numpy as np
import pandas as pd
import io
from datetime import datetime
from utils import load_model

model = load_model()

st.set_page_config(page_title="Assurance AI", layout="wide")

st.title("🛡️ Assurance PRO - Évaluation du Risque Client")
st.markdown("Système intelligent de tarification assurance")

# =========================
# 👤 PROFIL
# =========================
st.header("👤 Profil assuré")

col1, col2, col3 = st.columns(3)

with col1:
    age = st.slider("Âge", 18, 80, 30)
    sexe = st.selectbox("Sexe", ["Homme", "Femme"])
    situation = st.selectbox("Situation matrimoniale", ["Célibataire", "Marié(e)", "Divorcé(e)"])

with col2:
    profession = st.selectbox("Profession", ["Fonctionnaire", "Salarié", "Indépendant", "Sans emploi"])
    anciennete = st.number_input("Ancienneté (années)", 0, 40, 5)

with col3:
    fumeur = st.radio("Fumeur", ["Oui", "Non"])
    sport = st.radio("Activité sportive", ["Oui", "Non"])

# =========================
# 💰 FINANCES
# =========================
st.header("💰 Situation financière")

revenu = st.number_input("Revenu mensuel (FCFA)", 0, 10000000, 300000)

# =========================
# 🛡️ ASSURANCE
# =========================
st.header("🛡️ Assurance")

type_assurance = st.selectbox("Type d'assurance", [
    "Santé",
    "Vie",
    "Automobile",
    "Habitation"
])

couverture = st.number_input("Montant de couverture (FCFA)", 0, 50000000, 5000000)

duree = st.slider("Durée (années)", 1, 30, 5)

# =========================
# 🚀 ANALYSE
# =========================
if st.button("📊 Évaluer le risque"):

    input_data = np.array([[age, revenu, couverture]])

    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)[0][1]

    risk = round((1 - proba) * 100, 2)

    # =========================
    # 💳 SCORE
    # =========================
    st.subheader("📊 Score de risque")

    if risk < 30:
        niveau = "🟢 Faible"
        coefficient = 0.02
    elif risk < 60:
        niveau = "🟡 Moyen"
        coefficient = 0.05
    else:
        niveau = "🔴 Élevé"
        coefficient = 0.1

    st.metric("Risque client", f"{risk} %", niveau)

    # =========================
    # 💰 PRIME
    # =========================
    prime_annuelle = couverture * coefficient
    prime_mensuelle = prime_annuelle / 12

    st.subheader("💰 Simulation prime")

    st.write(f"📌 Prime mensuelle : {prime_mensuelle:,.0f} FCFA")
    st.write(f"📌 Prime annuelle : {prime_annuelle:,.0f} FCFA")

    # =========================
    # 📊 GRAPHIQUE
    # =========================
    st.bar_chart({
        "Risque": [risk],
        "Sécurité": [100 - risk]
    })

    # =========================
    # 🧠 ANALYSE IA
    # =========================
    st.subheader("🧠 Analyse IA")

    if age > 60:
        st.warning("Âge élevé → risque plus important")

    if fumeur == "Oui":
        st.warning("Fumeur → risque augmenté")

    if revenu < 200000:
        st.warning("Faible revenu → risque financier")

    if prediction == 1:
        st.success("Profil acceptable pour assurance")
    else:
        st.error("Profil à risque élevé")

    # =========================
    # 📊 EXPORT EXCEL
    # =========================
    df = pd.DataFrame([{
        "Age": age,
        "Sexe": sexe,
        "Profession": profession,
        "Revenu": revenu,
        "Couverture": couverture,
        "Prime mensuelle": prime_mensuelle,
        "Prime annuelle": prime_annuelle,
        "Risque": risk
    }])

    buffer = io.BytesIO()
    df.to_excel(buffer, index=False)

    st.download_button("📥 Télécharger Excel", data=buffer)

    # =========================
    # 📄 PDF
    # =========================
    from fpdf import FPDF

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(200, 10, "RAPPORT ASSURANCE", ln=True)

    pdf.set_font("Arial", size=10)
    pdf.cell(200, 10, f"Age: {age}", ln=True)
    pdf.cell(200, 10, f"Risque: {risk}%", ln=True)
    pdf.cell(200, 10, f"Prime mensuelle: {prime_mensuelle:.0f}", ln=True)

    pdf_output = pdf.output(dest="S").encode("latin1")

    st.download_button("📄 Télécharger PDF", data=pdf_output)