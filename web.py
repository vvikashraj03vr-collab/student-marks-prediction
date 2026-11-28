import streamlit as st
import pandas as pd
from pathlib import Path

# PAGE CONFIG
st.set_page_config(
    page_title="Student Marks Predictor",
    page_icon="🎓",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eaf2ff, #f5f0ff);
}

.main-title {
    text-align: center;
    color: #173b72;
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 18px;
    margin-bottom: 30px;
}

.result {
    background: linear-gradient(120deg, #2563eb, #7c3aed);
    padding: 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
}

.result h1 {
    font-size: 55px;
    color: white;
}

.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    width: 100%;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}

.stButton button:hover {
    color: white;
    border: 2px solid #2563eb;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🎓 Student Marks Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart Academic Performance Prediction System</div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("## 📊 Enter Student Details")

st.write(
    "Provide the following information to estimate academic performance."
)


# INPUT SECTION
col1, col2 = st.columns(2)

with col1:
    attendance = st.number_input(
        "📅 Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=85.0
    )

    previous_marks = st.number_input(
        "📚 Previous Marks (out of 100)",
        min_value=0.0,
        max_value=100.0,
        value=75.0
    )

with col2:
    study_hours = st.number_input(
        "⏰ Study Hours Per Day",
        min_value=0.0,
        max_value=24.0,
        value=4.0
    )

    st.info(
        "💡 Tip: Consistent study habits and class attendance "
        "can support academic progress."
    )


st.divider()


# PREDICTION
if st.button("🚀 PREDICT STUDENT MARKS"):

    predicted_marks = (
        attendance * 0.20
        + previous_marks * 0.60
        + min(study_hours, 10) * 2
    )

    predicted_marks = max(0, min(100, predicted_marks))

    st.markdown("## 🎯 Prediction Result")

    st.markdown(
        f"""
        <div class="result">
            <h3>YOUR PREDICTED MARKS</h3>
            <h1>{predicted_marks:.2f} / 100</h1>
            <p>Estimated Academic Performance</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.progress(predicted_marks / 100)

    if predicted_marks >= 80:
        st.success("🌟 Excellent estimated performance!")

    elif predicted_marks >= 60:
        st.info("👏 Good estimated performance!")

    elif predicted_marks >= 40:
        st.warning("📖 Keep working consistently!")

    else:
        st.error("💪 More academic support may help!")

    st.caption(
        "Note: This is a rule-based estimate, not a guaranteed result "
        "or a trained machine-learning prediction."
    )



# FOOTER
st.markdown("---")

st.markdown(
    "<center>🎓 Student Marks Prediction System | Academic Project</center>",
    unsafe_allow_html=True
)
