import streamlit as st
import pandas as pd
import numpy as np
import io
from utils.styles import apply_styles
from utils.helpers import (
    render_sidebar, 
    FEATURE_INFO, 
    make_prediction, 
    get_random_sample, 
    add_to_history, 
    batch_prediction
)

# Page Setup
st.set_page_config(
    page_title="WinePredict - Prediction Portal",
    page_icon="🍷",
    layout="wide"
)

# Apply custom dark styles
apply_styles()

# Render synchronized sidebar
render_sidebar("Prediction")

st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
st.markdown('<h1 class="gradient-title" style="font-size: 2.8rem; margin-bottom: 5px;">🔮 Prediction Portal</h1>', unsafe_allow_html=True)
st.markdown('<p style="opacity: 0.8; margin-bottom: 25px;">Input individual physicochemical parameters or upload a batch CSV to run quality classification models in real-time.</p>', unsafe_allow_html=True)

# Tabs
tab_single, tab_batch = st.tabs(["🍷 Single Wine Analysis", "📂 Batch Processing (CSV)"])

# Initialize session state for single prediction inputs
for f_name, info in FEATURE_INFO.items():
    state_key = f"val_{f_name}"
    if state_key not in st.session_state:
        st.session_state[state_key] = info['default']

# --- TAB 1: SINGLE PREDICTION ---
with tab_single:
    col_inputs, col_results = st.columns([1.8, 1.2])
    
    with col_inputs:
        st.markdown('<h3 style="color:#FFB703; font-size:20px; margin-bottom:15px; font-family:\'Outfit\',sans-serif;">🔬 Physicochemical Inputs</h3>', unsafe_allow_html=True)
        
        # Group inputs into 3 columns
        icol1, icol2, icol3 = st.columns(3)
        
        user_inputs = {}
        
        with icol1:
            st.markdown("<p style='font-size:14px; font-weight:600; color:#FAFAFA; margin-bottom:10px;'>Acidity Levels</p>", unsafe_allow_html=True)
            for f_name in ['fixed acidity', 'volatile acidity', 'citric acid', 'pH']:
                info = FEATURE_INFO[f_name]
                user_inputs[f_name] = st.number_input(
                    label=info['label'],
                    min_value=info['min_val'],
                    max_value=info['max_val'],
                    value=st.session_state[f"val_{f_name}"],
                    step=info['step'],
                    help=info['help'],
                    key=f"field_{f_name}"
                )
                
        with icol2:
            st.markdown("<p style='font-size:14px; font-weight:600; color:#FAFAFA; margin-bottom:10px;'>Sugar, Salts & Weight</p>", unsafe_allow_html=True)
            for f_name in ['residual sugar', 'chlorides', 'density']:
                info = FEATURE_INFO[f_name]
                user_inputs[f_name] = st.number_input(
                    label=info['label'],
                    min_value=info['min_val'],
                    max_value=info['max_val'],
                    value=st.session_state[f"val_{f_name}"],
                    step=info['step'],
                    help=info['help'],
                    key=f"field_{f_name}"
                )
                
        with icol3:
            st.markdown("<p style='font-size:14px; font-weight:600; color:#FAFAFA; margin-bottom:10px;'>Sulphur Additives & Body</p>", unsafe_allow_html=True)
            for f_name in ['free sulfur dioxide', 'total sulfur dioxide', 'sulphates', 'alcohol']:
                info = FEATURE_INFO[f_name]
                user_inputs[f_name] = st.number_input(
                    label=info['label'],
                    min_value=info['min_val'],
                    max_value=info['max_val'],
                    value=st.session_state[f"val_{f_name}"],
                    step=info['step'],
                    help=info['help'],
                    key=f"field_{f_name}"
                )
        
        # Action Buttons Row
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
        bcol1, bcol2, bcol3, _ = st.columns([1, 1.4, 1, 2.6])
        
        with bcol1:
            predict_clicked = st.button("🔮 Predict", use_container_width=True)
            
        with bcol2:
            random_clicked = st.button("🎲 Random Sample", use_container_width=True)
            if random_clicked:
                sample = get_random_sample()
                if sample:
                    for key, val in sample.items():
                        if key in FEATURE_INFO:
                            st.session_state[f"val_{key}"] = float(val)
                    st.success("Loaded a random sample from dataset! Click Predict to check.")
                    st.rerun()
                    
        with bcol3:
            st.markdown('<div class="reset-btn">', unsafe_allow_html=True)
            reset_clicked = st.button("🔄 Reset", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
            if reset_clicked:
                for key, info in FEATURE_INFO.items():
                    st.session_state[f"val_{key}"] = info['default']
                st.success("Inputs reset to defaults.")
                st.rerun()

    with col_results:
        st.markdown('<h3 style="color:#FFB703; font-size:20px; margin-bottom:15px; font-family:\'Outfit\',sans-serif;">📊 Results</h3>', unsafe_allow_html=True)
        
        # Sync widget values back to session state to preserve inputs
        for f_name in FEATURE_INFO.keys():
            st.session_state[f"val_{f_name}"] = user_inputs[f_name]

        # Trigger prediction when requested or load active one
        res = None
        if predict_clicked:
            with st.spinner("Analyzing wine properties..."):
                res = make_prediction(user_inputs)
                if res:
                    st.session_state.current_prediction = res
                    # Log to history
                    add_to_history(user_inputs, res)
        else:
            res = st.session_state.current_prediction
            
        if res:
            category = res['category']
            badge_style = res['badge_style']
            score = res['quality']
            conf = res['confidence']
            
            # Stylize results container depending on wine quality rating
            card_class = f"glass-card result-card-{badge_style}"
            
            st.markdown(f'''
                <div class="{card_class}">
                    <h4 style="margin: 0 0 10px 0; font-size: 15px; opacity: 0.7; text-transform: uppercase; letter-spacing: 1px;">Sensory Quality Rating</h4>
                    <div style="display: flex; align-items: baseline; gap: 15px; margin-bottom: 10px;">
                        <span style="font-size: 58px; font-family:'Playfair Display', serif; font-weight: 800; color: #FAFAFA; line-height: 1;">{score}</span>
                        <span style="font-size: 18px; opacity: 0.6;">/ 10</span>
                        <span class="badge-{badge_style}" style="font-size: 14px; padding: 4px 12px; border-radius: 12px; font-weight: 600; margin-left: auto;">{category} Class</span>
                    </div>
                    
                    <p style="font-size: 13px; opacity: 0.85; margin: 15px 0 5px 0; line-height: 1.5;">
                        This wine has been classified as <b>{category}</b> based on its chemical profile.
                    </p>
                </div>
            ''', unsafe_allow_html=True)
            
            # Confidence Progress Bar
            st.markdown(f"**Prediction Confidence:** `{conf*100:.1f}%`")
            st.progress(conf)
            
            # Download prediction report
            st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
            
            report_text = f"""==========================================
WINE QUALITY PREDICTION REPORT
==========================================
Physicochemical Input Features:
------------------------------------------
Fixed Acidity:        {user_inputs['fixed acidity']:.2f} g/dm³
Volatile Acidity:     {user_inputs['volatile acidity']:.2f} g/dm³
Citric Acid:          {user_inputs['citric acid']:.2f} g/dm³
Residual Sugar:       {user_inputs['residual sugar']:.2f} g/dm³
Chlorides:            {user_inputs['chlorides']:.3f} g/dm³
Free Sulfur Dioxide:  {user_inputs['free sulfur dioxide']:.1f} mg/dm³
Total Sulfur Dioxide: {user_inputs['total sulfur dioxide']:.1f} mg/dm³
Density:              {user_inputs['density']:.4f} g/cm³
pH Value:             {user_inputs['pH']:.2f}
Sulphates:            {user_inputs['sulphates']:.2f} g/dm³
Alcohol Content:      {user_inputs['alcohol']:.2f} % vol
------------------------------------------
PREDICTION RESULTS:
------------------------------------------
Predicted Quality Score: {score}/10
Classification Category:  {category}
Prediction Confidence:   {conf*100:.1f}%
==========================================
Generated by WinePredict System (2026)
"""
            st.download_button(
                label="📄 Download Prediction Report",
                data=report_text,
                file_name=f"wine_prediction_report_{score}.txt",
                mime="text/plain",
                use_container_width=True
            )
            
        else:
            st.markdown('''
                <div class="glass-card" style="text-align: center; padding: 50px 20px; border-style: dashed; border-color: rgba(255,255,255,0.1);">
                    <p style="font-size: 28px; opacity: 0.6; margin: 0;">🍷</p>
                    <p style="font-size: 14px; opacity: 0.7; margin: 10px 0 0 0;">Enter physicochemical values and click <b>Predict</b> to see the analytical outcome here.</p>
                </div>
            ''', unsafe_allow_html=True)

    # History Table Section
    st.markdown("<div style='height: 35px;'></div>", unsafe_allow_html=True)
    st.markdown('<h2 style="font-size: 22px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 15px;">📜 Prediction History</h2>', unsafe_allow_html=True)
    
    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        
        # Format columns for display
        display_df = history_df.copy()
        
        # Calculate Average
        avg_score = display_df['quality'].mean()
        
        # Rearrange columns to put results first
        result_cols = ['quality', 'category', 'confidence']
        feature_cols = [col for col in display_df.columns if col not in result_cols and col != 'badge_style' and col != 'prob_dist']
        
        display_df = display_df[result_cols + feature_cols]
        display_df.rename(columns={
            'quality': 'Predicted Score',
            'category': 'Class Category',
            'confidence': 'Confidence'
        }, inplace=True)
        
        st.markdown(f"**Average Predicted Quality (Session):** `{avg_score:.2f} / 10` (Total Predictions: `{len(display_df)}`)")
        st.dataframe(display_df, use_container_width=True)
        
        # Download history CSV
        csv_buffer = io.StringIO()
        display_df.to_csv(csv_buffer, index=False)
        st.download_button(
            label="📥 Export Session History as CSV",
            data=csv_buffer.getvalue(),
            file_name="wine_predict_history.csv",
            mime="text/csv"
        )
    else:
        st.info("No predictions in this session yet.")

# --- TAB 2: BATCH PREDICTION ---
with tab_batch:
    st.markdown('<h3 style="color:#FFB703; font-size:20px; margin-bottom:15px; font-family:\'Outfit\',sans-serif;">📂 Bulk Processing Portal</h3>', unsafe_allow_html=True)
    st.markdown('''
        Upload a CSV file containing wine chemical features. 
        <b>CSV formatting requirements:</b> The file must include columns for each feature (e.g., <i>Fixed Acidity, Volatile Acidity, Citric Acid, Residual Sugar, Chlorides, Free Sulfur Dioxide, Total Sulfur Dioxide, Density, pH, Sulphates, Alcohol</i>). Headers are case-insensitive and spacing/underscores are automatically parsed.
    ''', unsafe_allow_html=True)
    
    # Download template CSV
    template_df = pd.DataFrame([FEATURE_INFO[f]['default'] for f in FEATURE_INFO.keys()]).T
    template_df.columns = list(FEATURE_INFO.keys())
    template_csv = template_df.to_csv(index=False)
    
    st.download_button(
        label="📥 Download CSV Template",
        data=template_csv,
        file_name="wine_predict_template.csv",
        mime="text/csv"
    )
    
    st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])
    
    if uploaded_file is not None:
        with st.spinner("Processing batch file..."):
            df_results, summary = batch_prediction(uploaded_file)
            
            if df_results is not None and summary is not None:
                st.success("Batch prediction completed successfully!")
                
                # Show key metrics in 3 columns
                mcol1, mcol2, mcol3 = st.columns(3)
                
                with mcol1:
                    st.metric(label="Total Batched Wines", value=f"{summary['total_samples']} records")
                with mcol2:
                    st.metric(label="Average Quality Score", value=f"{summary['avg_quality']:.2f} / 10")
                with mcol3:
                    # Most frequent category
                    max_cat = max(summary['category_counts'], key=summary['category_counts'].get)
                    st.metric(label="Predominant Class", value=f"{max_cat}")
                    
                st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
                
                # Display Results Table
                st.markdown("#### Predict Results Output Table")
                st.dataframe(df_results, use_container_width=True)
                
                # Export results CSV
                out_buffer = io.StringIO()
                df_results.to_csv(out_buffer, index=False)
                
                st.download_button(
                    label="📥 Export Batch Prediction Results (CSV)",
                    data=out_buffer.getvalue(),
                    file_name="wine_batch_prediction_results.csv",
                    mime="text/csv",
                    use_container_width=True
                )
                
                # Charts section
                st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
                st.markdown("#### Quality Classification Distribution")
                
                # Convert classes and categories into plot-friendly shapes
                cat_df = pd.DataFrame({
                    'Category': list(summary['category_counts'].keys()),
                    'Count': list(summary['category_counts'].values())
                })
                
                # Bar chart
                import plotly.express as px
                fig = px.bar(
                    cat_df, 
                    x='Category', 
                    y='Count', 
                    color='Category',
                    title='Wine Count by Quality Category',
                    color_discrete_map={
                        'Excellent': '#2ecc71',
                        'Good': '#3498db',
                        'Average': '#f1c40f',
                        'Poor': '#e74c3c'
                    }
                )
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font_color='#FAFAFA'
                )
                st.plotly_chart(fig, use_container_width=True)
