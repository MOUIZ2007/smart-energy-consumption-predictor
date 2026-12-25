import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Energy AI | الذكاء الاصطناعي للطاقة",
    page_icon="⚡",
    layout="wide"
)

# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #07152f, #101d3d, #07152f);
    color: white;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3, p, label {
    color: white;
}

.hero {
    background: linear-gradient(110deg, #0879d9, #00c6b7);
    padding: 35px 25px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 8px 25px rgba(0, 190, 220, 0.18);
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #e9ffff;
    font-size: 17px;
    margin: 0;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102d63, #081a3c);
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #173d76, #102b57);
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #24518b;
}

[data-testid="stMetricValue"] {
    color: #00d9e8;
    font-weight: bold;
}

.stButton > button {
    background: linear-gradient(90deg, #00b9e8, #00c9a7);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    font-size: 17px;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #009fc9, #00a98e);
    color: white;
    border: none;
}

.result-card {
    background: linear-gradient(120deg, #0879d9, #00bda9);
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
}

.result-card h2 {
    color: white;
    font-size: 22px;
}

.result-card h1 {
    color: white;
    font-size: 52px;
    font-weight: 800;
    margin: 10px;
}

.section-title {
    font-size: 25px;
    font-weight: bold;
    margin-top: 25px;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    color: #a9bddb;
    padding: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD TRAINED MODEL
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("energy_model.pkl")

model = load_model()

# ==========================================
# 4. INITIALIZE SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_prediction" not in st.session_state:
    st.session_state.last_prediction = None

# ==========================================
# 5. MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>⚡ Smart Energy Consumption Predictor</h1>
    <p>نظام ذكي للتنبؤ باستهلاك الطاقة</p>
    <p>AI-powered energy estimation and intelligent monitoring dashboard</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. SIDEBAR INPUT PARAMETERS
# ==========================================

st.sidebar.markdown("## ⚙️ Input Parameters")
st.sidebar.markdown("## معايير الإدخال")

st.sidebar.divider()

temperature = st.sidebar.slider(
    "🌡️ Temperature | درجة الحرارة (°C)",
    min_value=15.0,
    max_value=40.0,
    value=30.0,
    step=0.5
)

humidity = st.sidebar.slider(
    "💧 Humidity | الرطوبة (%)",
    min_value=20.0,
    max_value=90.0,
    value=50.0,
    step=1.0
)

num_devices = st.sidebar.number_input(
    "🔌 Number of Devices | عدد الأجهزة",
    min_value=1,
    max_value=10,
    value=5,
    step=1
)

hours = st.sidebar.slider(
    "⏱️ Operating Hours | ساعات التشغيل",
    min_value=1.0,
    max_value=24.0,
    value=8.0,
    step=0.5
)

st.sidebar.divider()

st.sidebar.caption(
    "Adjust the parameters to estimate energy consumption."
)

st.sidebar.caption(
    "غيّر القيم للحصول على تقدير استهلاك الطاقة."
)

# ==========================================
# 7. INPUT PARAMETERS DASHBOARD
# ==========================================

st.markdown(
    '<div class="section-title">📊 Current Input Parameters | معايير الإدخال الحالية</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🌡️ Temperature",
    f"{temperature:.1f} °C",
    "درجة الحرارة"
)

col2.metric(
    "💧 Humidity",
    f"{humidity:.1f} %",
    "الرطوبة"
)

col3.metric(
    "🔌 Devices",
    f"{num_devices}",
    "عدد الأجهزة"
)

col4.metric(
    "⏱️ Operating Hours",
    f"{hours:.1f} h",
    "ساعات التشغيل"
)

st.divider()

# ==========================================
# 8. PREDICTION SECTION
# ==========================================

st.markdown(
    '<div class="section-title">⚡ Energy Consumption Prediction | التنبؤ باستهلاك الطاقة</div>',
    unsafe_allow_html=True
)

if st.button(
    "⚡ Calculate Energy Consumption | احسب استهلاك الطاقة",
    use_container_width=True
):

    data = pd.DataFrame([{
        "temperature": temperature,
        "humidity": humidity,
        "num_devices": num_devices,
        "hours": hours
    }])

    prediction = float(model.predict(data)[0])

    st.session_state.last_prediction = prediction

    st.session_state.history.append({
        "Temperature (°C)": temperature,
        "Humidity (%)": humidity,
        "Devices": num_devices,
        "Operating Hours": hours,
        "Predicted Consumption": round(prediction, 2)
    })

    st.success(
        "Prediction completed successfully! | اكتمل التنبؤ بنجاح!"
    )

if st.session_state.last_prediction is not None:

    prediction = st.session_state.last_prediction

    st.markdown(f"""
    <div class="result-card">
        <h2>Estimated Energy Consumption</h2>
        <h2>استهلاك الطاقة التقديري</h2>
        <h1>{prediction:.2f}</h1>
        <p>Predicted value generated by the trained Random Forest model</p>
        <p>القيمة التقديرية الناتجة عن نموذج التعلم الآلي</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# 9. INPUT PARAMETERS CHART
# ==========================================

st.markdown(
    '<div class="section-title">📈 Input Parameters Overview | نظرة عامة على المدخلات</div>',
    unsafe_allow_html=True
)

chart_data = pd.DataFrame({
    "Parameter": [
        "Temperature",
        "Humidity",
        "Devices",
        "Operating Hours"
    ],
    "Value": [
        temperature,
        humidity,
        num_devices,
        hours
    ]
})

st.bar_chart(
    chart_data.set_index("Parameter"),
    color="#00c6d7"
)

st.divider()

# ==========================================
# 10. PREDICTION HISTORY
# ==========================================

st.markdown(
    '<div class="section-title">📋 Prediction History | سجل التوقعات</div>',
    unsafe_allow_html=True
)

if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"Total Predictions: {len(history_df)} | "
        f"إجمالي التوقعات: {len(history_df)}"
    )

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8")

    col_download, col_clear = st.columns(2)

    with col_download:
        st.download_button(
            label="📥 Download History | تحميل السجل",
            data=csv_data,
            file_name="prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col_clear:
        if st.button(
            "🗑️ Clear History | مسح السجل",
            use_container_width=True
        ):
            st.session_state.history = []
            st.rerun()

else:

    st.info(
        "No predictions yet. Start by making a prediction! "
        "| لا توجد توقعات حتى الآن. ابدأ بإجراء تنبؤ!"
    )

# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    ⚡ Smart Energy Consumption Predictor
    <br>
    Machine Learning Project | مشروع تعلم آلي
    <br>
    Powered by Python, Streamlit and Random Forest
</div>
""", unsafe_allow_html=True)