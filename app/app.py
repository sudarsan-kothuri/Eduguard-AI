import streamlit as st
import pandas as pd
import numpy as np
from src.predict import predict_student

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Dropout AI Dashboard", layout="wide")

# ------------------ PREMIUM CSS ------------------
st.markdown("""
<style>

/* 🌈 Gradient Background */
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* 🧊 Glass Card */
.card {
    background: rgba(255, 255, 255, 0.95);
    padding: 20px;
    border-radius: 15px;
    color: black;
    margin-bottom: 15px;
    box-shadow: 0px 8px 30px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
}

/* ✨ Card Hover */
.card:hover {
    transform: translateY(-10px) scale(1.03);
    box-shadow: 0px 12px 40px rgba(0,0,0,0.4);
}

/* 🎯 Title */
.title {
    font-size: 34px;
    font-weight: bold;
    color: white;
}

/* Subtitle */
.subtitle {
    color: #dddddd;
}

/* 🚀 Button Style */
.stButton>button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
    border: none;
    transition: all 0.3s ease;
}

/* 🔥 Button Hover */
.stButton>button:hover {
    transform: scale(1.08);
    background: linear-gradient(90deg, #36d1dc, #5b86e5);
    box-shadow: 0px 6px 20px rgba(0,0,0,0.3);
}

/* ⚡ Fade Animation */
.fade-in {
    animation: fadeIn 0.8s ease-in;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}

</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.markdown('<div class="title fade-in">🎓 Dropout Prediction Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-powered student risk analysis system</div>', unsafe_allow_html=True)

# ------------------ SIDEBAR INPUT ------------------
st.sidebar.header("📥 Student Input")

age = st.sidebar.slider("Age", 10, 20, 15)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
attendance = st.sidebar.slider("Attendance (%)", 0, 100, 75)
marks = st.sidebar.slider("Marks (%)", 0, 100, 60)
income = st.sidebar.number_input("Family Income", value=20000)
parent_edu = st.sidebar.selectbox("Parent Education", [0,1,2,3])
distance = st.sidebar.slider("Distance (km)", 0, 20, 5)

gender_val = 1 if gender == "Male" else 0
data = [age, gender_val, attendance, marks, income, parent_edu, distance]

# ------------------ LIVE SUMMARY ------------------
st.markdown("### 📊 Live Input Summary")

col1, col2, col3 = st.columns(3)
col1.metric("Attendance", f"{attendance}%")
col2.metric("Marks", f"{marks}%")
col3.metric("Distance", f"{distance} km")

# ------------------ INSTANT FEEDBACK ------------------
st.markdown("### ⚡ Instant Feedback")

if attendance < 50:
    st.warning("⚠️ Attendance is low")
if marks < 40:
    st.warning("⚠️ Marks are low")
if income < 20000:
    st.info("ℹ️ Financial support may help")

# ------------------ PREDICT ------------------
if st.sidebar.button("🚀 Analyze Student"):

    pred, prob = predict_student(data)
    prob_percentage = round(prob * 100, 2)

    st.markdown("---")

    # ------------------ METRICS ------------------
    col1, col2, col3 = st.columns(3)

    col1.markdown(f'<div class="card fade-in">🎯 <b>Risk Score</b><br><h2>{prob_percentage}%</h2></div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="card fade-in">📊 <b>Attendance</b><br><h2>{attendance}%</h2></div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="card fade-in">📚 <b>Marks</b><br><h2>{marks}%</h2></div>', unsafe_allow_html=True)

    # ------------------ PROGRESS ------------------
    st.subheader("📊 Risk Level")
    st.progress(int(prob * 100))

    st.markdown("---")

    # ------------------ RESULT ------------------
    st.subheader("🎯 Student Status & Guidance")

    # 🟢 LOW RISK
    if prob <= 0.3:
        st.success(f"🟢 SAFE ZONE ({prob_percentage}%)")

        st.markdown('<div class="card fade-in">🌟 Excellent performance! Keep it up.</div>', unsafe_allow_html=True)

        # 🎓 SCHOLARSHIPS
        st.subheader("🎓 Scholarship Opportunities")

        scholarships = []

        if marks >= 85:
            scholarships.append("🏆 National Merit Scholarship")
            scholarships.append("🎓 INSPIRE Scholarship")

        if income < 20000:
            scholarships.append("💰 NSP Scholarship")
            scholarships.append("📘 Pre/Post Matric Scholarship")

        if attendance >= 80 and marks >= 70:
            scholarships.append("🌟 State Merit Scholarship")

        scholarships.append("📚 Private Scholarships (Tata, Reliance)")

        for s in scholarships:
            st.markdown(f'<div class="card fade-in">{s}</div>', unsafe_allow_html=True)

        st.markdown('<div class="card fade-in">🚀 Keep growing — success is yours!</div>', unsafe_allow_html=True)

    # 🟡 MEDIUM RISK
    elif prob <= 0.7:
        st.warning(f"🟡 NEEDS ATTENTION ({prob_percentage}%)")

        st.markdown('<div class="card fade-in">⚠️ Improve attendance and study habits.</div>', unsafe_allow_html=True)

        st.markdown('<div class="card fade-in">🎯 Target scholarships by improving marks above 75%.</div>', unsafe_allow_html=True)

        st.markdown('<div class="card fade-in">🚀 Small improvements lead to big success.</div>', unsafe_allow_html=True)

    # 🔴 HIGH RISK
    else:
        st.error(f"🔴 HIGH RISK ({prob_percentage}%)")

        st.markdown('<div class="card fade-in">🚨 Immediate action required. Focus on basics.</div>', unsafe_allow_html=True)

        st.markdown('<div class="card fade-in">❤️ It’s never too late to improve.</div>', unsafe_allow_html=True)

    st.markdown("---")

    # ------------------ CHART ------------------
    st.subheader("📈 Performance Overview")

    chart_data = pd.DataFrame({
        "Metrics": ["Attendance", "Marks"],
        "Values": [attendance, marks]
    })

    st.bar_chart(chart_data.set_index("Metrics"))