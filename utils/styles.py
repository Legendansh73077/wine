import streamlit as st

def get_custom_css():
    """Returns CSS string containing custom design styles for the application."""
    css = """
    <style>
    /* Google Fonts import */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Playfair+Display:ital,wght@0,600;0,800;1,600&display=swap');
    
    /* Set main fonts */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Title and headers */
    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
    }
    
    /* Background Styling */
    .stApp {
        background: radial-gradient(circle at 10% 20%, rgba(14, 17, 23, 1) 0%, rgba(20, 26, 38, 1) 90.1%);
        color: #FAFAFA;
    }
    
    /* Glassmorphism Card Style */
    .glass-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .glass-card:hover {
        transform: translateY(-4px);
        border-color: rgba(255, 183, 3, 0.3); /* Secondary accent gold border on hover */
        box-shadow: 0 12px 40px 0 rgba(139, 0, 0, 0.25); /* Burgundy shadow glow */
    }
    
    /* Elegant Title Gradient */
    .gradient-title {
        background: linear-gradient(135deg, #FFB703 0%, #FF6B6B 50%, #8B0000 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
        text-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    /* Sidebar styling overrides */
    section[data-testid="stSidebar"] {
        background-color: #0A0D14 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Metric Card Enhancements */
    div[data-testid="metric-container"] {
        background: rgba(30, 41, 59, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 12px 18px;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.2);
    }
    
    /* Customized Buttons */
    div.stButton > button {
        background: linear-gradient(135deg, #8B0000 0%, #5E0000 100%) !important;
        color: #FAFAFA !important;
        border: 1px solid rgba(255, 183, 3, 0.2) !important;
        border-radius: 24px !important;
        padding: 10px 28px !important;
        font-weight: 600 !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 4px 15px rgba(139, 0, 0, 0.3) !important;
        width: auto;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #FFB703 0%, #FF8F00 100%) !important;
        color: #0E1117 !important;
        border-color: #FFB703 !important;
        transform: scale(1.05) !important;
        box-shadow: 0 6px 20px rgba(255, 183, 3, 0.4) !important;
    }
    div.stButton > button:active {
        transform: scale(0.98) !important;
    }
    
    /* Secondary/Reset buttons */
    .reset-btn div.stButton > button {
        background: rgba(30, 41, 59, 0.6) !important;
        color: #FAFAFA !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        box-shadow: none !important;
    }
    .reset-btn div.stButton > button:hover {
        background: rgba(255, 255, 255, 0.1) !important;
        color: #FAFAFA !important;
        border-color: rgba(255, 255, 255, 0.2) !important;
    }
    
    /* Custom Badge/Label Styles */
    .badge-excellent {
        background-color: rgba(46, 204, 113, 0.15);
        color: #2ecc71;
        border: 1px solid #2ecc71;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-good {
        background-color: rgba(52, 152, 219, 0.15);
        color: #3498db;
        border: 1px solid #3498db;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-average {
        background-color: rgba(241, 196, 15, 0.15);
        color: #f1c40f;
        border: 1px solid #f1c40f;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-poor {
        background-color: rgba(231, 76, 60, 0.15);
        color: #e74c3c;
        border: 1px solid #e74c3c;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 600;
        display: inline-block;
    }
    
    /* Result card background gradient */
    .result-card-excellent {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(46, 204, 113, 0.1) 100%);
        border: 1px solid rgba(46, 204, 113, 0.3) !important;
    }
    .result-card-good {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(52, 152, 219, 0.1) 100%);
        border: 1px solid rgba(52, 152, 219, 0.3) !important;
    }
    .result-card-average {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(241, 196, 15, 0.1) 100%);
        border: 1px solid rgba(241, 196, 15, 0.3) !important;
    }
    .result-card-poor {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.7) 0%, rgba(231, 76, 60, 0.1) 100%);
        border: 1px solid rgba(231, 76, 60, 0.3) !important;
    }

    /* Pulse animation */
    @keyframes pulse {
        0% { transform: scale(1); opacity: 0.9; }
        50% { transform: scale(1.02); opacity: 1; }
        100% { transform: scale(1); opacity: 0.9; }
    }
    .pulsing-card {
        animation: pulse 3s infinite ease-in-out;
    }
    
    /* Glassmorphism sidebar logo container */
    .sidebar-logo {
        text-align: center;
        padding: 15px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 12px;
        margin-bottom: 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    </style>
    """
    return css

def apply_styles():
    """Applies the custom CSS to the current Streamlit page."""
    st.markdown(get_custom_css(), unsafe_allow_html=True)
