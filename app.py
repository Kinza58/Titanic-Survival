
import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
model = joblib.load("Logistic_Regression_Heart.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #101126, #211b38, #15172e);
    color: white;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #292044, #17152d);
    border-right: 1px solid #e879b5;
}

h1, h2, h3 {
    color: #ff8fbd !important;
}

p, label {
    color: #f4eafa !important;
}

[data-testid="stMetric"] {
    background: #29233f;
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #e879b5;
}

.stButton > button {
    background: linear-gradient(90deg, #ff6b9d, #ed3d85);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 12px 30px;
    font-size: 18px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #ff8fbd;
    color: #17152d;
    border: none;
}

[data-testid="stForm"] {
    background: rgba(255,255,255,0.06);
    padding: 25px;
    border: 1px solid #80517c;
    border-radius: 20px;
}

.result-card {
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
    font-size: 23px;
    font-weight: bold;
}

.low-risk {
    background: #103b32;
    border: 2px solid #42e6a4;
    color: #42e6a4;
}

.high-risk {
    background: #491c30;
    border: 2px solid #ff6685;
    color: #ff8da4;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("<h1 style='text-align:center;'>❤️</h1>",
                unsafe_allow_html=True)

    st.markdown("<h2 style='text-align:center;'>Heart Care</h2>",
                unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🩺 About This App")

    st.write(
        "This application uses Machine Learning "
        "to predict the risk of heart disease."
    )

    st.markdown("---")

    st.markdown("### How It Works")

    st.write("1. Enter patient details")
    st.write("2. Click Predict")
    st.write("3. View prediction result")

    st.markdown("---")

    st.markdown("### ❤️ Healthy Heart")

    st.write("Take care of your heart and maintain a healthy lifestyle.")

    st.markdown("---")

    st.caption("Made with ❤️ by Kinza")

# ---------------- MAIN HEADER ----------------
st.markdown("""
<div style="text-align:center; padding:15px;">

<h1 style="font-size:42px;">
❤️ Heart Disease Prediction
</h1>

<h3 style="color:white !important;">
Check Your Risk. Stay Healthy!
</h3>

<p style="color:#ff9ecb !important;">
Machine Learning Based Prediction System
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- INPUT FORM ----------------

st.markdown("## 🩺 Patient Information")

st.write("Please provide the following details:")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 👤 Basic Information")

        age = st.slider("Age", 18, 100, 40)

        sex = st.selectbox("Sex", ["M", "F"])

        resting_bp = st.number_input(
            "Resting Blood Pressure (mm Hg)",
            80, 200, 120
        )

        cholesterol = st.number_input(
            "Cholesterol (mg/dL)",
            100, 600, 200
        )

        fasting_bs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dL",
            [0, 1]
        )

        max_hr = st.slider(
            "Maximum Heart Rate",
            60, 220, 150
        )

    with col2:

        st.markdown("### ❤️ Heart Information")

        chest_pain = st.selectbox(
            "Chest Pain Type",
            ["ATA", "NAP", "TA", "ASY"]
        )

        resting_ecg = st.selectbox(
            "Resting ECG",
            ["Normal", "ST", "LVH"]
        )

        exercise_angina = st.selectbox(
            "Exercise-Induced Angina",
            ["Y", "N"]
        )

        oldpeak = st.slider(
            "Oldpeak (ST Depression)",
            0.0, 6.0, 1.0
        )

        st_slope = st.selectbox(
            "ST Slope",
            ["Up", "Flat", "Down"]
        )

    st.markdown("---")

    submitted = st.form_submit_button(
        "❤️ Predict Heart Disease Risk"
    )

# ---------------- PREDICTION ----------------

if submitted:

    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1
    }

    input_df = pd.DataFrame([raw_input])

    # Add missing columns
    for col in expected_columns:

        if col not in input_df.columns:
            input_df[col] = 0

    # Arrange columns
    input_df = input_df[expected_columns]

    # Scaling
    scaled_input = scaler.transform(input_df)

    # Model prediction
    prediction = model.predict(scaled_input)[0]

    st.markdown("---")

    st.markdown("## 📊 Prediction Result")

    if prediction == 1:

        st.markdown("""
        <div class="result-card high-risk">

        ⚠️ High Risk of Heart Disease

        <p style="font-size:16px;">
        Please consult a qualified healthcare professional.
        </p>

        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="result-card low-risk">

        ✅ Low Risk of Heart Disease

        <p style="font-size:16px;">
        Continue maintaining a healthy lifestyle!
        </p>

        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Note: This is an educational machine learning "
        "prediction, not a medical diagnosis."
    )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#ff9ecb; padding:15px;">

Made with ❤️ by Kinza | Heart Disease Prediction System

</div>
""", unsafe_allow_html=True)
