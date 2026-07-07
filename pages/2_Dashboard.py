import streamlit as st
import pandas as pd
import numpy as np
import os
import plotly.express as px
import plotly.figure_factory as ff
from utils.styles import apply_styles
from utils.helpers import render_sidebar, load_ml_assets

# Page config
st.set_page_config(
    page_title="WinePredict - Dashboard",
    page_icon="🍷",
    layout="wide"
)

# Apply custom dark styles
apply_styles()

# Render custom sidebar
render_sidebar("Dashboard")

st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
st.markdown('<h1 class="gradient-title" style="font-size: 2.8rem; margin-bottom: 5px;">📊 Analytics Dashboard</h1>', unsafe_allow_html=True)
st.markdown('<p style="opacity: 0.8; margin-bottom: 25px;">Interactive visualizations exploring the physicochemical attributes, relationships, correlations, and feature importances of the Wine Quality dataset.</p>', unsafe_allow_html=True)

# Load dataset and model assets
DATASET_PATH = os.path.join('dataset', 'winequality-red.csv')
_, _, eval_results = load_ml_assets()

if not os.path.exists(DATASET_PATH):
    st.error("Dataset not found. Please train the model first to download and prepare the dataset.")
else:
    # Load dataset
    df = pd.read_csv(DATASET_PATH, sep=';')
    
    # KPI metrics row
    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    with mcol1:
        st.metric(label="Total Wine Records", value=f"{len(df):,}")
    with mcol2:
        st.metric(label="Average Quality Score", value=f"{df['quality'].mean():.2f} / 10")
    with mcol3:
        st.metric(label="Median Alcohol %", value=f"{df['alcohol'].median()}%")
    with mcol4:
        st.metric(label="Missing Values", value="0")
        
    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    # Dashboard Grid
    row1_col1, row1_col2 = st.columns([1, 1])
    
    with row1_col1:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🍷 Wine Quality Class Distribution</h3>
            </div>
        ''', unsafe_allow_html=True)
        # Quality distribution pie chart
        quality_counts = df['quality'].value_counts().reset_index()
        quality_counts.columns = ['Quality Score', 'Count']
        quality_counts = quality_counts.sort_values(by='Quality Score')
        
        fig_pie = px.pie(
            quality_counts, 
            values='Count', 
            names='Quality Score',
            color='Quality Score',
            color_discrete_sequence=px.colors.sequential.YlOrRd[::-1],
            hole=0.4
        )
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            legend_title_text='Quality Score',
            margin=dict(t=10, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with row1_col2:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🎯 Model Feature Importances</h3>
            </div>
        ''', unsafe_allow_html=True)
        # Feature importances from trained model
        if eval_results and 'feature_importances' in eval_results:
            fi = eval_results['feature_importances']
            fi_df = pd.DataFrame({
                'Feature': list(fi.keys()),
                'Importance': list(fi.values())
            }).sort_values(by='Importance', ascending=True)
            
            fig_fi = px.bar(
                fi_df,
                x='Importance',
                y='Feature',
                orientation='h',
                color='Importance',
                color_continuous_scale='Reds'
            )
            fig_fi.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='#FAFAFA',
                xaxis_title='Relative Importance',
                yaxis_title=None,
                coloraxis_showscale=False,
                margin=dict(t=10, b=10, l=10, r=10)
            )
            st.plotly_chart(fig_fi, use_container_width=True)
        else:
            st.info("Feature importance data is missing. Please re-run the training script.")

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    row2_col1, row2_col2 = st.columns([1, 1])
    
    with row2_col1:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🍷 Alcohol Content vs. Wine Quality</h3>
            </div>
        ''', unsafe_allow_html=True)
        # Box plot of Alcohol vs Quality
        fig_box_alc = px.box(
            df,
            x='quality',
            y='alcohol',
            color='quality',
            color_discrete_sequence=px.colors.sequential.Reds_r,
            labels={'quality': 'Quality Score', 'alcohol': 'Alcohol (% vol)'}
        )
        fig_box_alc.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_box_alc, use_container_width=True)
        
    with row2_col2:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🧪 Volatile Acidity vs. Wine Quality</h3>
            </div>
        ''', unsafe_allow_html=True)
        # Box plot of Volatile Acidity vs Quality (unpleasant at high levels)
        fig_box_acid = px.box(
            df,
            x='quality',
            y='volatile acidity',
            color='quality',
            color_discrete_sequence=px.colors.sequential.YlOrBr_r,
            labels={'quality': 'Quality Score', 'volatile acidity': 'Volatile Acidity (g/dm³)'}
        )
        fig_box_acid.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_box_acid, use_container_width=True)

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)
    
    row3_col1, row3_col2 = st.columns([1.1, 0.9])
    
    with row3_col1:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">🔥 Feature Correlation Matrix Heatmap</h3>
            </div>
        ''', unsafe_allow_html=True)
        
        # Calculate correlation matrix
        corr = df.corr()
        
        # Generate Plotly Heatmap
        fig_heat = px.imshow(
            corr,
            text_auto=".2f",
            color_continuous_scale='RdBu_r',
            aspect='auto'
        )
        fig_heat.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            margin=dict(t=10, b=10, l=10, r=10),
            coloraxis_showscale=False
        )
        st.plotly_chart(fig_heat, use_container_width=True)
        
    with row3_col2:
        st.markdown('''
            <div class="glass-card" style="padding: 10px 20px;">
                <h3 style="color:#FFB703; font-size:18px; margin: 5px 0 15px 0; font-family:\'Outfit\',sans-serif;">📈 Sulphates vs. Alcohol Distribution</h3>
            </div>
        ''', unsafe_allow_html=True)
        # Scatter plot of Sulphates vs Alcohol colored by Quality
        fig_scat = px.scatter(
            df,
            x='alcohol',
            y='sulphates',
            color='quality',
            color_continuous_scale='Reds',
            labels={'alcohol': 'Alcohol (%)', 'sulphates': 'Sulphates (g/dm³)', 'quality': 'Quality'},
            opacity=0.7
        )
        fig_scat.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            margin=dict(t=10, b=10, l=10, r=10)
        )
        st.plotly_chart(fig_scat, use_container_width=True)
        
    # Additional Single Feature Distribution Analyzer
    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
    st.markdown('<h2 style="font-size: 24px; color: #FAFAFA; border-left: 4px solid #8B0000; padding-left: 10px; margin-bottom: 20px;">🧪 Distribution Analyzer</h2>', unsafe_allow_html=True)
    
    sel_feat = st.selectbox(
        "Select a chemical feature to analyze its distribution in the dataset:",
        options=[c for c in df.columns if c != 'quality']
    )
    
    if sel_feat:
        fig_hist = px.histogram(
            df,
            x=sel_feat,
            color='quality',
            marginal='box', # add boxplot on top
            hover_data=df.columns,
            color_discrete_sequence=px.colors.sequential.Reds_r,
            labels={'quality': 'Quality Score'}
        )
        fig_hist.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#FAFAFA',
            margin=dict(t=15, b=15, l=15, r=15)
        )
        st.plotly_chart(fig_hist, use_container_width=True)
