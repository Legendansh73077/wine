import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from utils.styles import apply_styles
from utils.helpers import render_sidebar, load_ml_assets

# Page setup
st.set_page_config(
    page_title="WinePredict - Model Information",
    page_icon="🍷",
    layout="wide"
)

# Apply custom dark styles
apply_styles()

# Render custom sidebar
render_sidebar("Model Information")

st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
st.markdown('<h1 class="gradient-title" style="font-size: 2.8rem; margin-bottom: 5px;">🤖 Model Evaluation & Metrics</h1>', unsafe_allow_html=True)
st.markdown('<p style="opacity: 0.8; margin-bottom: 25px;">A detailed breakdown of the machine learning model pipeline, parameters, classification report, Confusion Matrix, and ROC curves.</p>', unsafe_allow_html=True)

# Load model assets
model, _, eval_results = load_ml_assets()

if eval_results is None:
    st.error("Model metrics are not available. Please run `train_model.py` first to generate evaluation results.")
else:
    # Model Meta Info Row
    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    with mcol1:
        st.metric(label="Model Algorithm", value="Random Forest", delta="Ensemble")
    with mcol2:
        st.metric(label="Total Estimators", value="200 Trees", delta="Parallelized")
    with mcol3:
        st.metric(label="Classification Accuracy", value=f"{eval_results['accuracy']*100:.2f}%", delta="Stable")
    with mcol4:
        st.metric(label="Test Split Size", value="20% (320 samples)", delta="Stratified")
        
    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    # Classification Report Section
    st.markdown('<h2 style="font-size: 24px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 20px;">📊 Classification Report</h2>', unsafe_allow_html=True)
    
    # Parse Classification Report
    cr = eval_results['classification_report']
    cr_records = []
    
    for key, val in cr.items():
        if key in ['accuracy', 'macro avg', 'weighted avg'] or key.isdigit():
            name = f"Class {key}" if key.isdigit() else key.title()
            if key == 'accuracy':
                cr_records.append({
                    'Class/Metric': 'Overall Accuracy',
                    'Precision': '-',
                    'Recall': '-',
                    'F1-Score': f"{val:.4f}",
                    'Support': f"{cr['weighted avg']['support']:,}"
                })
            else:
                cr_records.append({
                    'Class/Metric': name,
                    'Precision': f"{val['precision']:.4f}",
                    'Recall': f"{val['recall']:.4f}",
                    'F1-Score': f"{val['f1-score']:.4f}",
                    'Support': f"{val['support']:,}"
                })
                
    cr_df = pd.DataFrame(cr_records)
    st.dataframe(cr_df, use_container_width=True, hide_index=True)
    
    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
    
    # Confusion Matrix & ROC Curve Row
    col_cm, col_roc = st.columns([1, 1])
    
    with col_cm:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🧩 Confusion Matrix Heatmap</h3>
            </div>
        ''', unsafe_allow_html=True)
        
        # Load and parse confusion matrix
        cm = eval_results['confusion_matrix']
        classes = eval_results['classes']
        class_labels = [f"Class {c}" for c in classes]
        
        fig_cm = px.imshow(
            cm,
            x=class_labels,
            y=class_labels,
            text_auto=True,
            color_continuous_scale='Reds',
            labels=dict(x="Predicted Quality", y="Actual Quality")
        )
        fig_cm.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            margin=dict(t=10, b=10, l=10, r=10),
            coloraxis_showscale=False
        )
        st.plotly_chart(fig_cm, use_container_width=True)
        
    with col_roc:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">📈 Multi-Class ROC Curves (One-vs-Rest)</h3>
            </div>
        ''', unsafe_allow_html=True)
        
        # Load ROC data
        roc_data = eval_results['roc_data']
        
        fig_roc = go.Figure()
        
        # Draw diagonal reference line
        fig_roc.add_trace(go.Scatter(
            x=[0, 1], y=[0, 1],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.3)', width=1, dash='dash'),
            name='Random Guessing'
        ))
        
        # Add ROC curve for each class
        colors = ['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#3498db', '#9b59b6']
        for i, (c, data) in enumerate(roc_data.items()):
            fpr = data['fpr']
            tpr = data['tpr']
            auc_val = data['auc']
            color = colors[i % len(colors)]
            
            fig_roc.add_trace(go.Scatter(
                x=fpr, y=tpr,
                mode='lines',
                line=dict(color=color, width=2),
                name=f"Class {c} (AUC = {auc_val:.3f})"
            ))
            
        fig_roc.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            xaxis_title='False Positive Rate (FPR)',
            yaxis_title='True Positive Rate (TPR)',
            legend=dict(yanchor="bottom", y=0.01, xanchor="right", x=0.99),
            margin=dict(t=10, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_roc, use_container_width=True)

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    # Model Explanation details
    st.markdown('<h2 style="font-size: 24px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 20px;">🔬 Pipeline Architecture</h2>', unsafe_allow_html=True)
    
    st.markdown('''
        <div class="glass-card">
            <p style="font-size:14px; line-height:1.7; margin:0 0 12px 0;">
                The classification pipeline is designed for robustness against class imbalance and multi-collinearity:
            </p>
            <ol style="font-size:13px; line-height:1.7; padding-left:20px; margin:0; opacity:0.85;">
                <li><b>Stratified Data Splitting:</b> The dataset is divided using <code>stratify=y</code> to ensure training and testing splits contain the same proportion of wine qualities. This prevents the model from ignoring rare qualities (such as 3 and 8).</li>
                <li><b>Feature Standardization:</b> Physicochemical features are normalized using <code>StandardScaler</code>: $z = (x - \mu) / \sigma$. This prevents variables with high magnitudes (such as Total Sulfur Dioxide) from dominating distance calculations.</li>
                <li><b>Random Forest Ensemble:</b> An ensemble of 200 independent Decision Trees is fit. The final classification is determined by majority vote. We employ <code>class_weight="balanced"</code> to automatically penalize majority classes and boost focus on minority classes, maximizing F1 scores across poor and excellent categories.</li>
            </ol>
        </div>
    ''', unsafe_allow_html=True)
