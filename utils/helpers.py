import os
import joblib
import pandas as pd
import numpy as np
import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_extras.switch_page_button import switch_page

# Paths
MODEL_PATH = os.path.join('models', 'model.pkl')
SCALER_PATH = os.path.join('models', 'scaler.pkl')
EVAL_PATH = os.path.join('models', 'eval_results.pkl')
DATASET_PATH = os.path.join('dataset', 'winequality-red.csv')

# Feature details for ranges, steps, defaults, and descriptions
FEATURE_INFO = {
    'fixed acidity': {
        'label': 'Fixed Acidity (g/dm³)',
        'min_val': 3.0, 'max_val': 16.0, 'default': 8.3, 'step': 0.1,
        'help': 'Most acids involved with wine are fixed or nonvolatile (do not evaporate readily). Typical range: 4.0 - 15.0'
    },
    'volatile acidity': {
        'label': 'Volatile Acidity (g/dm³)',
        'min_val': 0.05, 'max_val': 2.0, 'default': 0.52, 'step': 0.01,
        'help': 'The amount of acetic acid in wine, which at too high levels can lead to an unpleasant vinegar taste. Typical range: 0.1 - 1.2'
    },
    'citric acid': {
        'label': 'Citric Acid (g/dm³)',
        'min_val': 0.0, 'max_val': 1.0, 'default': 0.27, 'step': 0.01,
        'help': 'Found in small quantities, citric acid can add freshness and flavor to wines. Typical range: 0.0 - 0.8'
    },
    'residual sugar': {
        'label': 'Residual Sugar (g/dm³)',
        'min_val': 0.5, 'max_val': 16.5, 'default': 2.5, 'step': 0.1,
        'help': 'The amount of sugar remaining after fermentation stops. Typical range: 1.0 - 15.0'
    },
    'chlorides': {
        'label': 'Chlorides (g/dm³)',
        'min_val': 0.01, 'max_val': 0.65, 'default': 0.087, 'step': 0.001,
        'help': 'The amount of salt in the wine. Typical range: 0.03 - 0.2'
    },
    'free sulfur dioxide': {
        'label': 'Free Sulfur Dioxide (mg/dm³)',
        'min_val': 1.0, 'max_val': 75.0, 'default': 15.0, 'step': 1.0,
        'help': 'Prevents microbial growth and oxidation of wine. Typical range: 1 - 70'
    },
    'total sulfur dioxide': {
        'label': 'Total Sulfur Dioxide (mg/dm³)',
        'min_val': 6.0, 'max_val': 289.0, 'default': 46.0, 'step': 1.0,
        'help': 'Amount of free and bound forms of SO2; in low concentrations, it is undetectable, but at high levels, it is unpleasant. Typical range: 6 - 280'
    },
    'density': {
        'label': 'Density (g/cm³)',
        'min_val': 0.985, 'max_val': 1.005, 'default': 0.9967, 'step': 0.0001,
        'help': 'The density of wine is close to that of water, depending on the percentage of alcohol and sugar content. Typical range: 0.990 - 1.003'
    },
    'pH': {
        'label': 'pH Value',
        'min_val': 2.7, 'max_val': 4.1, 'default': 3.31, 'step': 0.01,
        'help': 'Describes how acidic or basic a wine is on a scale from 0 (very acidic) to 14 (very basic). Typical range: 2.8 - 4.0'
    },
    'sulphates': {
        'label': 'Sulphates (g/dm³)',
        'min_val': 0.3, 'max_val': 2.0, 'default': 0.65, 'step': 0.01,
        'help': 'A wine additive which can contribute to sulfur dioxide gas (SO2) levels. Act as an antimicrobial and antioxidant. Typical range: 0.3 - 1.6'
    },
    'alcohol': {
        'label': 'Alcohol (% vol)',
        'min_val': 8.0, 'max_val': 15.0, 'default': 10.4, 'step': 0.1,
        'help': 'The percent alcohol content of the wine. Typical range: 8.0 - 14.5'
    }
}

@st.cache_resource
def load_ml_assets():
    """Loads the trained Random Forest model, scaler, and evaluation results."""
    try:
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH)
        eval_results = joblib.load(EVAL_PATH)
        return model, scaler, eval_results
    except Exception as e:
        st.error(f"Error loading model files: {e}. Please run model training first.")
        return None, None, None

def get_wine_category(score):
    """Maps numerical quality score to a descriptive category."""
    if score <= 4:
        return "Poor", "poor"
    elif score <= 6:
        return "Average", "average"
    elif score == 7:
        return "Good", "good"
    else:
        return "Excellent", "excellent"

def make_prediction(features_dict):
    """
    Takes a dictionary of feature values, scales them, and runs predictions.
    Returns: predicted_class, confidence, probabilities, category, class_badge
    """
    model, scaler, _ = load_ml_assets()
    if model is None or scaler is None:
        return None
        
    # Convert dictionary to DataFrame with correct column names (same as training)
    features_df = pd.DataFrame([features_dict])
    
    # Scale features
    features_scaled = scaler.transform(features_df)
    
    # Run prediction
    pred_class = int(model.predict(features_scaled)[0])
    pred_proba = model.predict_proba(features_scaled)[0]
    
    # Map class index to classes
    classes = model.classes_
    class_idx = np.where(classes == pred_class)[0][0]
    confidence = float(pred_proba[class_idx])
    
    # Map probability to classes for distribution charts
    prob_dist = {int(c): float(p) for c, p in zip(classes, pred_proba)}
    
    category, badge_style = get_wine_category(pred_class)
    
    return {
        'quality': pred_class,
        'confidence': confidence,
        'prob_dist': prob_dist,
        'category': category,
        'badge_style': badge_style
    }

def get_random_sample():
    """Loads the dataset and picks a random sample of features."""
    if os.path.exists(DATASET_PATH):
        try:
            df = pd.read_csv(DATASET_PATH, sep=';')
            sample = df.sample(1, random_state=np.random.randint(1, 10000))
            features = sample.drop(columns=['quality']).iloc[0].to_dict()
            features['actual_quality'] = int(sample['quality'].iloc[0])
            return features
        except Exception as e:
            st.warning(f"Could not load random sample: {e}")
    return None

def init_session_states():
    """Initializes history and page navigation states."""
    if 'history' not in st.session_state:
        st.session_state.history = []
    if 'current_prediction' not in st.session_state:
        st.session_state.current_prediction = None
    if 'active_tab' not in st.session_state:
        st.session_state.active_tab = "Home"

def add_to_history(inputs, result):
    """Adds a prediction record to the history list in session state."""
    record = {**inputs, **result}
    st.session_state.history.append(record)

def batch_prediction(file):
    """
    Performs predictions on an uploaded CSV file.
    Returns: df_results, summary_metrics
    """
    model, scaler, _ = load_ml_assets()
    if model is None or scaler is None:
        return None, None
        
    try:
        # Read the file
        df = pd.read_csv(file)
        
        # Verify columns
        required_cols = list(FEATURE_INFO.keys())
        # Replace underscore / spacing discrepancies
        df.columns = [c.replace('_', ' ').lower().strip() for c in df.columns]
        
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns in CSV: {', '.join(missing)}")
            
        # Select and order feature columns
        X = df[required_cols]
        
        # Scale features
        X_scaled = scaler.transform(X)
        
        # Predict
        preds = model.predict(X_scaled)
        probs = model.predict_proba(X_scaled)
        
        # Add predictions and confidence to df
        df_results = df.copy()
        df_results['predicted_quality'] = preds
        
        # Get confidence for the predicted class
        classes = model.classes_
        confidences = []
        categories = []
        for i, pred in enumerate(preds):
            idx = np.where(classes == pred)[0][0]
            confidences.append(probs[i][idx])
            cat, _ = get_wine_category(pred)
            categories.append(cat)
            
        df_results['prediction_confidence'] = confidences
        df_results['quality_category'] = categories
        
        # Calculate summary metrics
        summary = {
            'total_samples': len(df_results),
            'avg_quality': float(df_results['predicted_quality'].mean()),
            'category_counts': df_results['quality_category'].value_counts().to_dict(),
            'class_counts': df_results['predicted_quality'].value_counts().to_dict()
        }
        
        return df_results, summary
    except Exception as e:
        st.error(f"Error processing CSV: {e}")
        return None, None

def render_sidebar(active_page):
    """Renders the styled navigation sidebar and handles redirection."""
    with st.sidebar:
        # Logo Card
        st.markdown('''
            <div class="sidebar-logo">
                <h1 style="color:#FFB703; font-size: 26px; margin: 0; font-family: 'Playfair Display', serif; font-weight: 800;">🍷 WinePredict</h1>
                <p style="color:#FAFAFA; font-size: 11px; margin: 2px 0 0 0; opacity: 0.7; letter-spacing: 1px; text-transform: uppercase;">Quality AI Platform</p>
            </div>
        ''', unsafe_allow_html=True)
        
        # Menu Options
        options = ["Home", "Prediction", "Dashboard", "Model Information", "About"]
        icons = ["house-door-fill", "magic", "bar-chart-line-fill", "cpu-fill", "info-circle-fill"]
        
        # Active Index
        try:
            default_index = options.index(active_page)
        except ValueError:
            default_index = 0
            
        selected = option_menu(
            menu_title=None,
            options=options,
            icons=icons,
            menu_icon=None,
            default_index=default_index,
            styles={
                "container": {"padding": "0!important", "background-color": "transparent"},
                "icon": {"color": "#FFB703", "font-size": "15px"}, 
                "nav-link": {"font-size": "14px", "text-align": "left", "margin": "5px 0px", "color": "#E2E8F0", "border-radius": "10px", "transition": "all 0.2s"},
                "nav-link-selected": {"background": "linear-gradient(135deg, #8B0000 0%, #5E0000 100%)", "font-weight": "600", "border-left": "4px solid #FFB703"},
            }
        )
        
        # Meta info
        st.markdown("<div style='height: 50px;'></div>", unsafe_allow_html=True)
        st.markdown("---")
        st.markdown('''
            <div style="font-size: 11px; opacity: 0.6; line-height: 1.6; padding-left: 5px;">
                <p style="margin: 0;"><b>Platform:</b> SaaS Dashboard</p>
                <p style="margin: 0;"><b>Model:</b> Random Forest Clf</p>
                <p style="margin: 0;"><b>Version:</b> 1.0.0 (Stable)</p>
                <p style="margin: 8px 0 0 0;">© 2026 WinePredict Corp.</p>
            </div>
        ''', unsafe_allow_html=True)
        
        # Trigger page redirection
        if selected != active_page:
            if selected == "Home":
                switch_page("app")
            elif selected == "Prediction":
                switch_page("Prediction")
            elif selected == "Dashboard":
                switch_page("Dashboard")
            elif selected == "Model Information":
                switch_page("Model_Information")
            elif selected == "About":
                switch_page("About")
