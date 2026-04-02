import streamlit as st
import pandas as pd
import pickle
import os


base_path = os.path.dirname(__file__)
model_path = os.path.join(base_path, 'model', 'model.pkl')

model = pickle.load(open(model_path, 'rb'))


st.set_page_config(page_title="Anesthesia Decision System", layout="centered")

st.title("💉 Anesthesia Risk & Precaution System")
st.markdown("### Clinical Decision Support (Pre + Post Operative)")
st.markdown("---")


age = st.number_input("Age", 1, 100, 30)

gender = st.selectbox("Gender", ["Male", "Female"])

bmi = st.number_input("BMI", 10.0, 50.0, 22.0)

surgery_type = st.selectbox(
    "Surgery Type",
    ["Cardiovascular", "Orthopedic", "Neurological", "Cosmetic"]
)

duration = st.number_input("Surgery Duration (minutes)", 10, 500, 60)

anesthesia_type = st.selectbox(
    "Anesthesia Type",
    ["Local", "General"]
)

pain_level = st.slider("Pain Level", 1, 10, 5)

st.markdown("---")


gender_val = 1 if gender == "Male" else 0

surgery_val = ["Cardiovascular", "Orthopedic", "Neurological", "Cosmetic"].index(surgery_type)

anesthesia_val = ["Local", "General"].index(anesthesia_type)


if st.button("🔍 Analyze Patient"):

    input_data = pd.DataFrame([{
        'Age': age,
        'Gender': gender_val,
        'BMI': bmi,
        'SurgeryType': surgery_val,
        'SurgeryDuration': duration,
        'AnesthesiaType': anesthesia_val,
        'PainLevel': pain_level
    }])

   
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0]

    st.markdown("## 🧠 Risk Assessment")

    if prediction == 1:
        st.error(f"🔴 High Risk (Confidence: {round(probability[1]*100, 2)}%)")
    else:
        st.success(f"🟢 Low Risk (Confidence: {round(probability[0]*100, 2)}%)")

 
    st.markdown("## ⚠️ Identified Risk Factors")

    risk_found = False

    if age > 60:
        st.write("- Advanced age (>60)")
        risk_found = True

    if bmi > 30:
        st.write("- High BMI (>30)")
        risk_found = True

    if duration > 120:
        st.write("- Long surgery duration (>120 min)")
        risk_found = True

    if pain_level > 7:
        st.write("- Elevated pain level")
        risk_found = True

    if not risk_found:
        st.write("- No major risk factors detected")

  
    st.markdown("## 🛡️ Pre-Operative Precautions")

    if prediction == 1:
        st.write("- Ensure ICU readiness")
        st.write("- Assign experienced anesthetist")
        st.write("- Conduct detailed pre-anesthesia evaluation")
    else:
        st.write("- Standard pre-operative checks are sufficient")

    st.markdown("## 📊 Intra-Operative Monitoring")

    st.write("- Continuous blood pressure monitoring")
    st.write("- Monitor oxygen saturation (SpO2)")
    st.write("- Observe respiratory stability")

  
    st.markdown("## 🏥 Post-Operative Care")

    if prediction == 1:
        st.write("- ICU monitoring recommended")
        st.write("- Watch for respiratory complications")
        st.write("- Continuous observation required")
    else:
        st.write("- Standard recovery monitoring")