import streamlit as st
from utils.styles import apply_styles
from utils.helpers import render_sidebar

# Page setup
st.set_page_config(
    page_title="WinePredict - About",
    page_icon="🍷",
    layout="wide"
)

# Apply custom dark styles
apply_styles()

# Render custom sidebar
render_sidebar("About")

st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
st.markdown('<h1 class="gradient-title" style="font-size: 2.8rem; margin-bottom: 5px;">📖 About the Project</h1>', unsafe_allow_html=True)
st.markdown('<p style="opacity: 0.8; margin-bottom: 25px;">Understand the science behind wine quality prediction, the machine learning algorithms, the workflow, and the technology stack.</p>', unsafe_allow_html=True)

# Grid layout for content
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('''
        <div class="glass-card" style="height: 100%;">
            <h3 style="color:#FFB703; font-size:20px; margin-top:0; font-family:\'Outfit\',sans-serif;">🍇 Project Overview & Origin</h3>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                Predicting the quality of wine is traditionally a highly subjective process relying on expert wine tasters (sommeliers). However, sensory properties are ultimately driven by the underlying chemical compositions. 
            </p>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                This system bridges chemistry and computer science by employing data-driven machine learning models to objectively predict wine quality. The core dataset represents red variants of the Portuguese <b>"Vinho Verde"</b> wine, collected and analyzed by <i>Paulo Cortez et al.</i> in 2009.
            </p>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                By using physical tests (like measuring density and pH) and chemical tests (like measuring alcohol and sulphates), winemakers can evaluate their batches automatically and flag irregularities before sensory testing.
            </p>
            
            <h3 style="color:#FFB703; font-size:20px; margin-top:20px; font-family:\'Outfit\',sans-serif;">🤖 Machine Learning Concepts</h3>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                <b>Random Forest Classifier:</b> An ensemble learning method that builds multiple Decision Trees during training. It merges their predictions (voting) to get a more accurate and stable forecast. It is highly resistant to overfitting, handles non-linear relationships natively, and measures the importance of each chemical feature.
            </p>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                <b>Feature Scaling:</b> Standardizing the features ensures that variables with larger numeric scales (e.g. Total Sulfur Dioxide) do not skew the model. We fit a <code>StandardScaler</code> on training features and apply it to user inputs at runtime.
            </p>
        </div>
    ''', unsafe_allow_html=True)

with col2:
    st.markdown('''
        <div class="glass-card" style="height: 100%;">
            <h3 style="color:#FFB703; font-size:20px; margin-top:0; font-family:\'Outfit\',sans-serif;">⚙️ System Workflow Pipeline</h3>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                The platform works in four sequential steps:
            </p>
            <div style="font-size:13px; line-height:1.6; margin-left:10px; margin-bottom:20px; opacity:0.9;">
                <p><b>1. Preprocessing:</b> User inputs are captured through numerical fields or a CSV file. Data is automatically cleaned, validated, and normalized using the pre-loaded <code>scaler.pkl</code>.</p>
                <p><b>2. Classification:</b> The normalized features are fed into the loaded <code>model.pkl</code> (Random Forest), which calculates probability distributions across the quality classes (3 to 8).</p>
                <p><b>3. Assessment:</b> The class with the highest probability is returned as the predicted score, mapped to a category (Poor, Average, Good, or Excellent), and the winning probability is displayed as prediction confidence.</p>
                <p><b>4. Logging:</b> The system records the input features and outcomes, adding them to a downloadable session history table.</p>
            </div>
            
            <h3 style="color:#FFB703; font-size:20px; margin-top:20px; font-family:\'Outfit\',sans-serif;">💻 Platform Technology Stack</h3>
            <p style="font-size:14px; line-height:1.7; opacity:0.9;">
                The WinePredict application is built on top of a modern Python ecosystem:
            </p>
            <ul style="font-size:13px; line-height:1.6; padding-left:20px; opacity:0.9; margin:0;">
                <li><b>Streamlit:</b> Rapid framework for building clean web applications directly in Python.</li>
                <li><b>Scikit-learn:</b> Python machine learning library used for data splits, standard scaling, and training the Random Forest Classifier.</li>
                <li><b>Pandas & NumPy:</b> High-performance structures for parsing datasets, formatting arrays, and handling batch CSV processing.</li>
                <li><b>Plotly:</b> Interactive charting engine powering the distribution plots, confusion matrix, ROC curve, and correlations.</li>
                <li><b>Joblib:</b> Serializer used to save/load the trained machine learning pipeline.</li>
            </ul>
        </div>
    ''', unsafe_allow_html=True)
