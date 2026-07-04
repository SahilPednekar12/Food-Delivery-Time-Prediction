import streamlit as st
import pandas as pd
import pickle
import numpy as np
import matplotlib.pyplot as plt

# ---------- Page Configuration ----------
st.set_page_config(
    page_title="Delivery Time Predictor",
    page_icon="🛵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Custom CSS (Professional UI) ----------
st.markdown("""
<style>
    .main { background-color: #f8fafc; }
    .stApp { background-color: #f8fafc; }
    .css-1d391kg { background-color: #ffffff; border-right: 1px solid #e2e8f0; }
    h1, h2, h3 { color: #0f172a; }
    .big-title { font-size: 2.5rem; font-weight: 700; color: #0f172a; margin-bottom: 0.2rem; }
    .sub-title { font-size: 1.1rem; color: #475569; margin-bottom: 1.5rem; }
    .result-card {
        background-color: #ffffff;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
        border: 1px solid #e9edf4;
        text-align: center;
        margin-top: 1rem;
    }
    .result-label { font-size: 1.8rem; font-weight: 600; margin-bottom: 0.5rem; }
    .result-value { font-size: 3.2rem; font-weight: 700; color: #0f172a; }
    .footer {
        margin-top: 3rem;
        text-align: center;
        color: #94a3b8;
        font-size: 0.85rem;
        border-top: 1px solid #e2e8f0;
        padding-top: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Load Artifacts ----------
@st.cache_resource
def load_artifacts():
    with open('model/model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('model/scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('model/encoders.pkl', 'rb') as f:
        encoders = pickle.load(f)
    with open('model/feature_names.pkl', 'rb') as f:
        feature_names = pickle.load(f)
    return model, scaler, encoders, feature_names

try:
    model, scaler, encoders, feature_names = load_artifacts()
except FileNotFoundError as e:
    st.error(f"Artifact not found: {e}. Please run the notebooks first.")
    st.stop()

# ---------- Sidebar Inputs (User-Friendly Labels) ----------
st.sidebar.header("📦 Order Details")
st.sidebar.markdown("Adjust the parameters below to predict delivery time.")

with st.sidebar:
    distance = st.slider("📍 Distance (km)", min_value=0.0, max_value=25.0, value=5.0, step=0.1)
    
    # Dropdowns display human‑readable labels (classes_ from encoders)
    weather = st.selectbox("🌤️ Weather", encoders['Weather'].classes_)
    traffic = st.selectbox("🚦 Traffic Level", encoders['Traffic_Level'].classes_)
    time_of_day = st.selectbox("🕒 Time of Day", encoders['Time_of_Day'].classes_)
    vehicle = st.selectbox("🚗 Vehicle Type", encoders['Vehicle_Type'].classes_)
    
    prep_time = st.slider("⏱️ Preparation Time (min)", min_value=0, max_value=40, value=15)
    experience = st.slider("📅 Courier Experience (years)", min_value=0.0, max_value=15.0, value=3.0, step=0.5)

# ---------- Main Area ----------
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown('<div class="big-title">🛵 Delivery Time Predictor</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Estimate the total delivery time based on order and courier factors.</div>', unsafe_allow_html=True)

# Predict button
if st.sidebar.button("🚀 Predict Delivery Time", use_container_width=True):
    # ---------- Encoding (Background) ----------
    # Convert user's text selection to numerical code using saved encoders
    weather_enc = encoders['Weather'].transform([weather])[0]
    traffic_enc = encoders['Traffic_Level'].transform([traffic])[0]
    time_enc = encoders['Time_of_Day'].transform([time_of_day])[0]
    vehicle_enc = encoders['Vehicle_Type'].transform([vehicle])[0]

    # Build feature vector in the exact order used during training
    input_features = np.array([[distance, weather_enc, traffic_enc, time_enc,
                                vehicle_enc, prep_time, experience]])
    
    # Scale the input using the saved scaler
    input_scaled = scaler.transform(input_features)
    
    # Predict
    pred = model.predict(input_scaled)[0]

    # ---------- Display Result ----------
    st.markdown(f"""
        <div class="result-card">
            <div class="result-label">⏱️ Predicted Delivery Time</div>
            <div class="result-value">{pred:.1f} minutes</div>
        </div>
    """, unsafe_allow_html=True)

    # ---------- Feature Importance (only for Random Forest) ----------
    if hasattr(model, 'feature_importances_'):
        st.subheader("📊 Feature Importance")
        importance = model.feature_importances_
        # feature_names list is in the same order as training
        imp_df = pd.DataFrame({'Feature': feature_names, 'Importance': importance})
        imp_df = imp_df.sort_values('Importance', ascending=False)

        fig, ax = plt.subplots(figsize=(8,4))
        ax.barh(imp_df['Feature'], imp_df['Importance'], color='#2e86de')
        ax.set_xlabel('Importance', fontsize=12)
        ax.set_title('How each feature affects delivery time', fontsize=14)
        ax.invert_yaxis()
        st.pyplot(fig)

    # ---------- Optional: Show encoding mapping (transparency) ----------
    with st.expander("ℹ️ How categorical values are interpreted"):
        st.write("**Weather mapping:**", dict(zip(encoders['Weather'].classes_, 
                                                  encoders['Weather'].transform(encoders['Weather'].classes_))))
        st.write("**Traffic Level mapping:**", dict(zip(encoders['Traffic_Level'].classes_,
                                                        encoders['Traffic_Level'].transform(encoders['Traffic_Level'].classes_))))
        st.write("**Time of Day mapping:**", dict(zip(encoders['Time_of_Day'].classes_,
                                                      encoders['Time_of_Day'].transform(encoders['Time_of_Day'].classes_))))
        st.write("**Vehicle Type mapping:**", dict(zip(encoders['Vehicle_Type'].classes_,
                                                       encoders['Vehicle_Type'].transform(encoders['Vehicle_Type'].classes_))))
        st.caption("These numbers are used internally by the model, but you only see the original labels.")

else:
    # Placeholder before prediction
    st.markdown("""
        <div style="text-align: center; padding: 3rem 1rem; background-color: #ffffff; border-radius: 16px; border: 1px dashed #cbd5e1;">
            <p style="font-size: 1.5rem; color: #64748b;">👈 Adjust the parameters in the sidebar and click <strong>Predict</strong></p>
            <p style="color: #94a3b8;">The model uses a tuned Random Forest regression to estimate delivery time.</p>
        </div>
    """, unsafe_allow_html=True)

# ---------- Footer ----------
st.markdown("""
    <div class="footer">
        Built with ❤️ using Streamlit & scikit-learn &bull; Model performance: MAE ~5.2 min, R² ~0.92
    </div>
""", unsafe_allow_html=True)