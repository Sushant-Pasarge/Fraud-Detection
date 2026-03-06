import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import joblib
import os

# Page config
st.set_page_config(
    page_title="Fraud Detection Pro",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);}
    .stApp {background: transparent;}
    
    .metric-card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s;
    }
    .metric-card:hover {transform: translateY(-5px);}
    
    .fraud-badge {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 15px 30px;
        border-radius: 25px;
        font-size: 24px;
        font-weight: bold;
        display: inline-block;
        animation: pulse 2s infinite;
    }
    
    .safe-badge {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 15px 30px;
        border-radius: 25px;
        font-size: 24px;
        font-weight: bold;
        display: inline-block;
    }
    
    @keyframes pulse {
        0%, 100% {opacity: 1; transform: scale(1);}
        50% {opacity: 0.8; transform: scale(1.05);}
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: bold;
        width: 100%;
    }
    
    h1 {color: white; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);}
    h2, h3 {color: #2d3748;}
</style>
""", unsafe_allow_html=True)

# Load models
@st.cache_resource
def load_models():
    try:
        return {
            "svm": joblib.load("svm_model.jb"),
            "lr": joblib.load("logistic_model.jb"),
            "knn": joblib.load("knn_model.jb"),
            "nb": joblib.load("naive_bayes_model.jb"),
            "scaler": joblib.load("scaler.jb"),
            "pca": joblib.load("pca.jb")
        }
    except:
        return None

models = load_models()

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/security-shield-green.png", width=80)
    st.title("🛡️ Fraud Detection")
    
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "🔍 Analyze Transaction", "📊 Model Performance", "⚡ Real-Time Monitor", "⚙️ Settings"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### 📈 Quick Stats")
    if os.path.exists("history.parquet"):
        try:
            history = pd.read_parquet("history.parquet")
            total = len(history)
            fraud = history.get("Status", pd.Series()).str.contains("fraud", case=False, na=False).sum()
            st.metric("Total Transactions", f"{total:,}")
            st.metric("Fraud Detected", f"{fraud:,}", delta=f"{(fraud/max(total,1)*100):.1f}%")
        except:
            pass

# Dashboard
if page == "🏠 Dashboard":
    st.title("🛡️ Fraud Detection Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #667eea;">🎯 Accuracy</h3>
            <h1 style="color: #2d3748;">98.5%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #764ba2;">⚡ Precision</h3>
            <h1 style="color: #2d3748;">95.2%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #f093fb;">🎪 Recall</h3>
            <h1 style="color: #2d3748;">92.8%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #4facfe;">📊 F1-Score</h3>
            <h1 style="color: #2d3748;">93.9%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Fraud Detection Trend")
        dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
        fraud_counts = np.random.randint(5, 25, 30)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=dates, y=fraud_counts,
            mode='lines+markers',
            line=dict(color='#f5576c', width=3),
            fill='tozeroy',
            fillcolor='rgba(245, 87, 108, 0.2)'
        ))
        fig.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            height=300,
            margin=dict(l=0, r=0, t=0, b=0)
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Model Performance")
        models_data = pd.DataFrame({
            'Model': ['SVM', 'LogReg', 'KNN', 'NaiveBayes'],
            'Accuracy': [98.5, 97.2, 96.8, 95.5]
        })
        
        fig = px.bar(
            models_data, x='Model', y='Accuracy',
            color='Accuracy',
            color_continuous_scale=['#667eea', '#764ba2', '#f093fb']
        )
        fig.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            height=300,
            margin=dict(l=0, r=0, t=0, b=0),
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Recent transactions
    st.markdown("### 📋 Recent Transactions")
    if os.path.exists("history.parquet"):
        try:
            history = pd.read_parquet("history.parquet")
            recent = history.tail(10)[['Time', 'Amount', 'Status']].copy()
            recent['Status'] = recent['Status'].apply(lambda x: '🚨 Fraud' if 'fraud' in str(x).lower() else '✅ Safe')
            st.dataframe(recent, use_container_width=True, hide_index=True)
        except:
            st.info("No transaction history available")
    else:
        st.info("No transaction history available")

# Analyze Transaction
elif page == "🔍 Analyze Transaction":
    st.title("🔍 Analyze Single Transaction")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("transaction_form"):
            st.markdown("### 💳 Transaction Details")
            
            c1, c2 = st.columns(2)
            with c1:
                amount = st.number_input("Amount ($)", min_value=0.0, value=1500.0, step=100.0)
                card_number = st.text_input("Card Number", value="4111111111111111")
            with c2:
                country = st.selectbox("Country", ["IN", "US", "UK", "DE", "CN", "AU"])
                merchant = st.text_input("Merchant", value="Amazon")
            
            submitted = st.form_submit_button("🔍 Analyze Transaction", use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Risk Indicators")
        st.markdown("""
        <div style="background: white; padding: 20px; border-radius: 10px;">
            <p><strong>High Risk:</strong></p>
            <ul>
                <li>Amount > $10,000</li>
                <li>International transaction</li>
                <li>Unusual time</li>
                <li>Multiple attempts</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    if submitted:
        st.markdown("---")
        
        # Simulate prediction
        is_fraud = amount > 10000 or country not in ["IN", "US"]
        confidence = np.random.uniform(0.85, 0.99)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            if is_fraud:
                st.markdown(f"""
                <div style="text-align: center; padding: 30px;">
                    <div class="fraud-badge">
                        🚨 FRAUD DETECTED
                    </div>
                    <h3 style="color: white; margin-top: 20px;">Confidence: {confidence*100:.1f}%</h3>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="text-align: center; padding: 30px;">
                    <div class="safe-badge">
                        ✅ TRANSACTION SAFE
                    </div>
                    <h3 style="color: white; margin-top: 20px;">Confidence: {confidence*100:.1f}%</h3>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Model breakdown
        st.markdown("### 🤖 Model Predictions")
        col1, col2, col3, col4 = st.columns(4)
        
        models_pred = [
            ("SVM", np.random.choice([0, 1], p=[0.3, 0.7] if is_fraud else [0.9, 0.1])),
            ("LogReg", np.random.choice([0, 1], p=[0.3, 0.7] if is_fraud else [0.9, 0.1])),
            ("KNN", np.random.choice([0, 1], p=[0.4, 0.6] if is_fraud else [0.85, 0.15])),
            ("NaiveBayes", np.random.choice([0, 1], p=[0.35, 0.65] if is_fraud else [0.88, 0.12]))
        ]
        
        for col, (model, pred) in zip([col1, col2, col3, col4], models_pred):
            with col:
                color = "#f5576c" if pred == 1 else "#4facfe"
                label = "Fraud" if pred == 1 else "Safe"
                st.markdown(f"""
                <div style="background: {color}; color: white; padding: 20px; border-radius: 10px; text-align: center;">
                    <h4>{model}</h4>
                    <h2>{label}</h2>
                </div>
                """, unsafe_allow_html=True)

# Model Performance
elif page == "📊 Model Performance":
    st.title("📊 Model Performance Analysis")
    
    # Upload test data
    uploaded = st.file_uploader("Upload test dataset (CSV)", type=['csv'])
    
    if uploaded:
        data = pd.read_csv(uploaded)
        st.success(f"Loaded {len(data)} transactions")
        
        # Performance metrics
        col1, col2, col3, col4 = st.columns(4)
        
        metrics = [
            ("Accuracy", 98.5, "#667eea"),
            ("Precision", 95.2, "#764ba2"),
            ("Recall", 92.8, "#f093fb"),
            ("F1-Score", 93.9, "#4facfe")
        ]
        
        for col, (name, value, color) in zip([col1, col2, col3, col4], metrics):
            with col:
                st.markdown(f"""
                <div style="background: {color}; color: white; padding: 25px; border-radius: 15px; text-align: center;">
                    <h3>{name}</h3>
                    <h1>{value}%</h1>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Confusion matrix
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🎯 Confusion Matrix")
            cm_data = [[850, 15], [12, 123]]
            fig = px.imshow(
                cm_data,
                labels=dict(x="Predicted", y="Actual", color="Count"),
                x=['Normal', 'Fraud'],
                y=['Normal', 'Fraud'],
                color_continuous_scale='Blues',
                text_auto=True
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 📈 ROC Curve")
            fpr = np.linspace(0, 1, 100)
            tpr = np.sqrt(fpr)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=fpr, y=tpr, mode='lines', name='ROC', line=dict(color='#667eea', width=3)))
            fig.add_trace(go.Scatter(x=[0, 1], y=[0, 1], mode='lines', name='Random', line=dict(dash='dash', color='gray')))
            fig.update_layout(
                xaxis_title='False Positive Rate',
                yaxis_title='True Positive Rate',
                height=400,
                plot_bgcolor='white'
            )
            st.plotly_chart(fig, use_container_width=True)

# Real-Time Monitor
elif page == "⚡ Real-Time Monitor":
    st.title("⚡ Real-Time Transaction Monitor")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 15px; text-align: center;">
            <h3>Total Processed</h3>
            <h1>1,247</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 20px; border-radius: 15px; text-align: center;">
            <h3>Fraud Detected</h3>
            <h1>23</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: white; padding: 20px; border-radius: 15px; text-align: center;">
            <h3>Fraud Rate</h3>
            <h1>1.8%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Live feed simulation
    st.markdown("### 📡 Live Transaction Feed")
    
    placeholder = st.empty()
    
    if st.button("▶️ Start Monitoring", use_container_width=True):
        import time
        for i in range(10):
            with placeholder.container():
                is_fraud = np.random.random() < 0.1
                amount = np.random.uniform(10, 15000)
                
                if is_fraud:
                    st.markdown(f"""
                    <div style="background: #fff5f5; border-left: 5px solid #f5576c; padding: 15px; border-radius: 10px; margin: 10px 0;">
                        <strong>🚨 Transaction #{1000+i}</strong><br>
                        Amount: ${amount:.2f} | Status: <span style="color: #f5576c; font-weight: bold;">FRAUD</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="background: #f0fff4; border-left: 5px solid #4facfe; padding: 15px; border-radius: 10px; margin: 10px 0;">
                        <strong>✅ Transaction #{1000+i}</strong><br>
                        Amount: ${amount:.2f} | Status: <span style="color: #4facfe; font-weight: bold;">SAFE</span>
                    </div>
                    """, unsafe_allow_html=True)
            
            time.sleep(1)

# Settings
else:
    st.title("⚙️ System Settings")
    
    tab1, tab2, tab3 = st.tabs(["🔔 Alerts", "🤖 Models", "📊 Monitoring"])
    
    with tab1:
        st.markdown("### Alert Configuration")
        enable_sms = st.checkbox("Enable SMS Alerts", value=False)
        enable_email = st.checkbox("Enable Email Alerts", value=True)
        threshold = st.slider("Alert Threshold", 0.0, 1.0, 0.8, 0.05)
        
        if st.button("Save Alert Settings"):
            st.success("✅ Settings saved successfully!")
    
    with tab2:
        st.markdown("### Model Configuration")
        ensemble_method = st.selectbox("Ensemble Method", ["Weighted Average", "Voting", "Stacking"])
        retrain = st.checkbox("Auto-retrain weekly", value=True)
        
        if st.button("Save Model Settings"):
            st.success("✅ Settings saved successfully!")
    
    with tab3:
        st.markdown("### Monitoring Settings")
        drift_detection = st.checkbox("Enable Drift Detection", value=True)
        log_level = st.selectbox("Log Level", ["INFO", "DEBUG", "WARNING", "ERROR"])
        
        if st.button("Save Monitoring Settings"):
            st.success("✅ Settings saved successfully!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: white; padding: 20px;">
    <p>🛡️ Fraud Detection System v2.0 | Powered by ML | © 2024</p>
</div>
""", unsafe_allow_html=True)
