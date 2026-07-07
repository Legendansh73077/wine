import streamlit as st
import os
from utils.styles import apply_styles
from utils.helpers import render_sidebar, init_session_states, load_ml_assets
from streamlit_extras.switch_page_button import switch_page

# Page Configuration
st.set_page_config(
    page_title="Wine Quality Prediction System",
    page_icon="🍷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state variables
init_session_states()

# Apply custom dark theme styles
apply_styles()

# Render custom sidebar
render_sidebar("Home")

# Main Page Header
st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
st.markdown('<h1 class="gradient-title" style="text-align: center; font-size: 3.2rem; margin-bottom: 5px;">🍷 Wine Quality Prediction System</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; opacity: 0.8; max-width: 900px; margin: 0 auto 30px auto; line-height: 1.6;">Leverage advanced Random Forest Machine Learning models to instantly evaluate, classify, and understand the chemical composition of wines. Built for winemakers, laboratories, and wine enthusiasts.</p>', unsafe_allow_html=True)

# Grid Layout: Hero section & banner image
col1, col2 = st.columns([1.1, 0.9])

with col1:
    st.markdown('''
        <div class="glass-card pulsing-card" style="height: 100%; display: flex; flex-direction: column; justify-content: center;">
            <h2 style="color: #FFB703; font-size: 26px; margin-top: 0;">SaaS-Enabled Analytical Intelligence</h2>
            <p style="font-size: 15px; line-height: 1.7; opacity: 0.9;">
                The Wine Quality Prediction System uses an optimized <b>Random Forest Classifier</b> trained on the UCI Red Wine Quality dataset. By analyzing 11 critical physicochemical properties (such as pH, alcohol content, acidity levels, and sulphates), the system predicts sensory quality and classifies wine into four distinct categories: <b>Poor, Average, Good, or Excellent</b>.
            </p>
            <h3 style="font-size: 18px; color: #FAFAFA; margin-top: 15px; margin-bottom: 8px;">Key Capabilities:</h3>
            <ul style="font-size: 14px; line-height: 1.6; padding-left: 20px; opacity: 0.9; margin-bottom: 20px;">
                <li><b>Single Predictions:</b> Input individual wine attributes with real-time feedback and prediction confidence.</li>
                <li><b>Batch CSV Predictions:</b> Upload large datasets and get immediate bulk reports ready for export.</li>
                <li><b>Interactive Dashboard:</b> Explore correlation matrices, feature importances, and distribution graphs.</li>
                <li><b>Model Insights:</b> Deep-dive into model metrics, ROC curves, and confusion matrices.</li>
            </ul>
        </div>
    ''', unsafe_allow_html=True)
    
    # Start Prediction Button (CTA)
    if st.button("🚀 Start Prediction", key="btn_start_pred"):
        switch_page("Prediction")

with col2:
    # Render the generated banner image inside a styled container
    banner_path = os.path.join('assets', 'hero_image.png')
    if os.path.exists(banner_path):
        st.markdown('<div class="glass-card" style="padding: 10px; display: flex; align-items: center; justify-content: center; height: 100%;">', unsafe_allow_html=True)
        st.image(banner_path, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('''
            <div class="glass-card" style="height: 100%; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #1E293B 0%, #8B0000 100%); min-height: 350px;">
                <h1 style="color: #FFB703; font-size: 48px; opacity: 0.5;">🍷 WinePredict</h1>
            </div>
        ''', unsafe_allow_html=True)

st.markdown('<div style="height: 20px;"></div>', unsafe_allow_html=True)

# Performance Metrics Section
st.markdown('<h2 style="font-size: 24px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 20px;">Platform Highlights</h2>', unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)

# Load metrics from eval_results
_, _, eval_results = load_ml_assets()
accuracy_val = f"{eval_results['accuracy']*100:.2f}%" if eval_results else "65.94%"
records_val = f"{eval_results['total_records']:,}" if eval_results else "1,599"
features_val = f"{eval_results['total_features']}" if eval_results else "11"

with m1:
    st.metric(label="Model Accuracy", value=accuracy_val, delta="Stable", help="Classifier accuracy evaluated on unseen test data.")
with m2:
    st.metric(label="Dataset Records", value=records_val, delta="Cleaned", help="Number of records analyzed during model training.")
with m3:
    st.metric(label="Chemical Features", value=features_val, delta="Physicochemical", help="Number of chemical factors evaluated.")
with m4:
    st.metric(label="Target Categories", value="4 Classes", delta="Poor to Excellent", help="Output categories: Poor (<=4), Average (5-6), Good (7), Excellent (>=8).")

st.markdown('<div style="height: 25px;"></div>', unsafe_allow_html=True)

# Features Guide Section
st.markdown('<h2 style="font-size: 24px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 20px;">Physicochemical Features Guide</h2>', unsafe_allow_html=True)

# 2-column list of features and details
col_f1, col_f2 = st.columns(2)

with col_f1:
    st.markdown('''
        <div class="glass-card" style="padding: 18px;">
            <p style="margin: 0 0 8px 0; font-size: 16px; color:#FFB703;"><b>🧪 Acidity Parameters</b></p>
            <ul style="font-size: 13px; line-height: 1.6; padding-left: 15px; margin: 0; opacity: 0.85;">
                <li><b>Fixed Acidity:</b> Represents stable, non-volatile acids (primarily tartaric) crucial to wine structure.</li>
                <li><b>Volatile Acidity:</b> Measures acetic acid gas. Excessive levels introduce an unpleasant vinegar taste.</li>
                <li><b>Citric Acid:</b> Naturally present in tiny quantities, adding freshness and tart fruit flavors to the profile.</li>
                <li><b>pH Level:</b> Describes acidity/basicity on a scale of 0-14. Wine is highly acidic (generally 2.8 - 4.0).</li>
            </ul>
        </div>
    ''', unsafe_allow_html=True)

with col_f2:
    st.markdown('''
        <div class="glass-card" style="padding: 18px;">
            <p style="margin: 0 0 8px 0; font-size: 16px; color:#FFB703;"><b>📊 Chemical Elements</b></p>
            <ul style="font-size: 13px; line-height: 1.6; padding-left: 15px; margin: 0; opacity: 0.85;">
                <li><b>Alcohol Content (%):</b> The percentage of ethanol by volume, heavily dictating body, warmth, and classification.</li>
                <li><b>Residual Sugar:</b> Sugar remaining post-fermentation. Red wines are typically dry with lower levels (< 3g).</li>
                <li><b>Sulphates:</b> A crucial preservative additive that releases sulfur dioxide (SO2) to prevent oxidation.</li>
                <li><b>Chlorides:</b> Represents the salt content in the wine, influencing savory qualities.</li>
                <li><b>Sulfur Dioxide (Free & Total):</b> Acts as an antimicrobial. Too much ruins aroma and causes headaches.</li>
            </ul>
        </div>
    ''', unsafe_allow_html=True)
