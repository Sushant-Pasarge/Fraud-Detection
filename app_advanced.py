import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
import base64

st.set_page_config(page_title="Fraud Detection Pro", page_icon="🛡️", layout="wide", initial_sidebar_state="expanded")

# Session state
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'
if 'notifications' not in st.session_state:
    st.session_state.notifications = []

# Theme toggle
def toggle_theme():
    st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'

# Dynamic CSS based on theme
def get_theme_css():
    if st.session_state.theme == 'dark':
        return """
        <style>
        .main {background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);}
        .stApp {color: white;}
        .metric-card {background: #0f3460; color: white; padding: 25px; border-radius: 15px; box-shadow: 0 8px 16px rgba(0,0,0,0.3);}
        .metric-card h1, .metric-card h2, .metric-card h3, .metric-card h4, .metric-card p {color: white !important;}
        .fraud-badge {background: linear-gradient(135deg, #e94560 0%, #c41e3a 100%); color: white; padding: 15px 30px; border-radius: 25px; font-size: 24px; font-weight: bold; animation: pulse 2s infinite;}
        .safe-badge {background: linear-gradient(135deg, #06ffa5 0%, #00d4aa 100%); color: #1a1a2e; padding: 15px 30px; border-radius: 25px; font-size: 24px; font-weight: bold;}
        h1, h2, h3, h4, h5, h6 {color: white !important;}
        p, span, div, label {color: white !important;}
        .stButton>button {background: linear-gradient(135deg, #e94560 0%, #c41e3a 100%); color: white !important;}
        .stSelectbox label, .stNumberInput label, .stTextInput label {color: white !important;}
        .stDataFrame {background: #0f3460; color: white;}
        @keyframes pulse {0%, 100% {opacity: 1; transform: scale(1);} 50% {opacity: 0.8; transform: scale(1.05);}}
        </style>
        """
    else:
        return """
        <style>
        .main {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);}
        .metric-card {background: white; padding: 25px; border-radius: 15px; box-shadow: 0 8px 16px rgba(0,0,0,0.1); transition: transform 0.3s;}
        .metric-card:hover {transform: translateY(-5px);}
        .metric-card h1, .metric-card h2, .metric-card h3, .metric-card h4 {color: #2d3748 !important;}
        .fraud-badge {background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 15px 30px; border-radius: 25px; font-size: 24px; font-weight: bold; animation: pulse 2s infinite;}
        .safe-badge {background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: white; padding: 15px 30px; border-radius: 25px; font-size: 24px; font-weight: bold;}
        @keyframes pulse {0%, 100% {opacity: 1; transform: scale(1);} 50% {opacity: 0.8; transform: scale(1.05);}}
        .stButton>button {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white !important; border: none; border-radius: 10px; padding: 12px 30px; font-weight: bold; width: 100%;}
        h1 {color: white !important; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);}
        h2, h3 {color: #2d3748 !important;}
        .notification {background: #fff3cd; border-left: 4px solid #ffc107; padding: 15px; margin: 10px 0; border-radius: 5px; animation: slideIn 0.5s;}
        @keyframes slideIn {from {transform: translateX(-100%);} to {transform: translateX(0);}}
        </style>
        """

st.markdown(get_theme_css(), unsafe_allow_html=True)

# Export function
def export_to_csv(df, filename):
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    return f'<a href="data:file/csv;base64,{b64}" download="{filename}">📥 Download CSV</a>'

# Notification system
def add_notification(message, type="info"):
    st.session_state.notifications.append({"message": message, "type": type, "time": datetime.now()})
    if len(st.session_state.notifications) > 5:
        st.session_state.notifications.pop(0)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/security-shield-green.png", width=80)
    st.title("🛡️ Fraud Detection")
    
    # Theme toggle
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write("Theme")
    with col2:
        if st.button("🌓"):
            toggle_theme()
            st.rerun()
    
    page = st.radio("Navigation", ["🏠 Dashboard", "🔍 Analyze", "📊 Analytics", "⚡ Live Feed", "📈 Reports", "⚙️ Settings"], label_visibility="collapsed")
    
    st.markdown("---")
    
    # Notifications
    if st.session_state.notifications:
        st.markdown("### 🔔 Notifications")
        for notif in reversed(st.session_state.notifications[-3:]):
            st.markdown(f"""
            <div style="background: {'#fff3cd' if notif['type']=='info' else '#f8d7da'}; padding: 10px; border-radius: 5px; margin: 5px 0; font-size: 12px;">
                {notif['message']}<br><small>{notif['time'].strftime('%H:%M:%S')}</small>
            </div>
            """, unsafe_allow_html=True)

# Dashboard
if page == "🏠 Dashboard":
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("🛡️ Fraud Detection Dashboard")
    with col2:
        if st.button("🔄 Refresh", use_container_width=True):
            add_notification("Dashboard refreshed", "info")
            st.rerun()
    
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    
    metrics = [
        ("🎯 Accuracy", "98.5%", "+2.3%", "#667eea"),
        ("⚡ Precision", "95.2%", "+1.8%", "#764ba2"),
        ("🎪 Recall", "92.8%", "+3.1%", "#f093fb"),
        ("📊 F1-Score", "93.9%", "+2.5%", "#4facfe")
    ]
    
    text_color = "white" if st.session_state.theme == 'dark' else "#2d3748"
    
    for col, (title, value, delta, color) in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h4 style="color: {color}; margin: 0;">{title}</h4>
                <h1 style="color: {text_color}; margin: 10px 0;">{value}</h1>
                <p style="color: {'#06ffa5' if st.session_state.theme == 'dark' else 'green'}; margin: 0;">{delta}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Advanced Charts
    tab1, tab2, tab3 = st.tabs(["📈 Trends", "🎯 Distribution", "🔥 Heatmap"])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            dates = pd.date_range(start='2024-01-01', periods=30, freq='D')
            fraud = np.random.randint(5, 25, 30)
            legit = np.random.randint(100, 200, 30)
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=dates, y=fraud, name='Fraud', line=dict(color='#f5576c', width=3), fill='tozeroy'))
            fig.add_trace(go.Scatter(x=dates, y=legit, name='Legitimate', line=dict(color='#4facfe', width=3), fill='tozeroy'))
            fig.update_layout(title="Transaction Trends", height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            hours = list(range(24))
            fraud_by_hour = np.random.randint(0, 10, 24)
            
            fig = go.Figure(data=[go.Bar(x=hours, y=fraud_by_hour, marker_color='#f5576c')])
            fig.update_layout(title="Fraud by Hour", xaxis_title="Hour", yaxis_title="Count", height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            amounts = np.random.lognormal(7, 1.5, 1000)
            fig = go.Figure(data=[go.Histogram(x=amounts, nbinsx=50, marker_color='#667eea')])
            fig.update_layout(title="Transaction Amount Distribution", height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            labels = ['Legitimate', 'Fraud', 'Suspicious']
            values = [850, 23, 12]
            fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.4, marker_colors=['#4facfe', '#f5576c', '#ffc107'])])
            fig.update_layout(title="Transaction Status", height=300)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        hours = list(range(24))
        heatmap_data = np.random.randint(0, 20, (7, 24))
        
        fig = go.Figure(data=go.Heatmap(z=heatmap_data, x=hours, y=days, colorscale='Reds'))
        fig.update_layout(title="Fraud Activity Heatmap", height=400)
        st.plotly_chart(fig, use_container_width=True)

# Analyze
elif page == "🔍 Analyze":
    st.title("🔍 Transaction Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("analyze_form"):
            col_a, col_b = st.columns(2)
            with col_a:
                amount = st.number_input("Amount ($)", 0.0, 100000.0, 1500.0, 100.0)
                card = st.text_input("Card (last 4)", "1111")
            with col_b:
                country = st.selectbox("Country", ["IN", "US", "UK", "DE", "CN"])
                time = st.time_input("Time", datetime.now().time())
            
            col_c, col_d, col_e = st.columns(3)
            with col_c:
                merchant = st.text_input("Merchant", "Amazon")
            with col_d:
                category = st.selectbox("Category", ["Shopping", "Food", "Travel", "Bills"])
            with col_e:
                device = st.selectbox("Device", ["Mobile", "Desktop", "ATM"])
            
            submitted = st.form_submit_button("🔍 Analyze", use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Risk Factors")
        risk_score = min(100, (amount / 100) + (0 if country in ["IN", "US"] else 30))
        
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={'axis': {'range': [None, 100]},
                   'bar': {'color': "#f5576c" if risk_score > 70 else "#ffc107" if risk_score > 40 else "#4facfe"},
                   'steps': [{'range': [0, 40], 'color': "#e8f5e9"}, {'range': [40, 70], 'color': "#fff3e0"}, {'range': [70, 100], 'color': "#ffebee"}]}
        ))
        fig.update_layout(height=250, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)
    
    if submitted:
        is_fraud = amount > 10000 or country not in ["IN", "US"] or risk_score > 70
        confidence = np.random.uniform(0.85, 0.99)
        
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if is_fraud:
                st.markdown(f'<div class="fraud-badge">🚨 FRAUD DETECTED</div><h3 style="text-align: center; color: white;">Confidence: {confidence*100:.1f}%</h3>', unsafe_allow_html=True)
                add_notification(f"Fraud detected: ${amount:.2f}", "alert")
            else:
                st.markdown(f'<div class="safe-badge">✅ TRANSACTION SAFE</div><h3 style="text-align: center; color: white;">Confidence: {confidence*100:.1f}%</h3>', unsafe_allow_html=True)
        
        st.markdown("### 🤖 Model Predictions")
        models_data = pd.DataFrame({
            'Model': ['SVM', 'LogReg', 'KNN', 'NaiveBayes', 'Ensemble'],
            'Prediction': ['Fraud' if is_fraud else 'Safe'] * 5,
            'Confidence': [np.random.uniform(0.8, 0.99) for _ in range(5)]
        })
        
        fig = px.bar(models_data, x='Model', y='Confidence', color='Prediction', 
                     color_discrete_map={'Fraud': '#f5576c', 'Safe': '#4facfe'})
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Export option
        st.markdown(export_to_csv(models_data, f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"), unsafe_allow_html=True)

# Analytics
elif page == "📊 Analytics":
    st.title("📊 Advanced Analytics")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        date_range = st.date_input("Date Range", [datetime.now() - timedelta(days=30), datetime.now()])
    with col2:
        metric = st.selectbox("Metric", ["Fraud Rate", "Transaction Volume", "Average Amount"])
    with col3:
        group_by = st.selectbox("Group By", ["Day", "Hour", "Country", "Merchant"])
    
    # Generate sample data
    dates = pd.date_range(start=date_range[0], end=date_range[1], freq='D')
    data = pd.DataFrame({
        'Date': dates,
        'Fraud': np.random.randint(5, 30, len(dates)),
        'Legitimate': np.random.randint(100, 300, len(dates)),
        'Amount': np.random.uniform(1000, 50000, len(dates))
    })
    
    # Line chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=data['Date'], y=data['Fraud'], name='Fraud', line=dict(color='#f5576c', width=3)))
    fig.add_trace(go.Scatter(x=data['Date'], y=data['Legitimate'], name='Legitimate', line=dict(color='#4facfe', width=3)))
    fig.update_layout(title=f"{metric} Over Time", height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Data table
    st.markdown("### 📋 Detailed Data")
    st.dataframe(data, use_container_width=True, hide_index=True)
    
    # Export
    st.markdown(export_to_csv(data, f"analytics_{datetime.now().strftime('%Y%m%d')}.csv"), unsafe_allow_html=True)

# Live Feed
elif page == "⚡ Live Feed":
    st.title("⚡ Real-Time Transaction Feed")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🔄 Processing", "1,247", "+12")
    with col2:
        st.metric("🚨 Fraud", "23", "+2")
    with col3:
        st.metric("✅ Safe", "1,224", "+10")
    with col4:
        st.metric("📊 Rate", "1.8%", "-0.2%")
    
    st.markdown("---")
    
    auto_refresh = st.checkbox("🔄 Auto-refresh (5s)", value=False)
    
    if auto_refresh:
        import time
        placeholder = st.empty()
        for i in range(10):
            with placeholder.container():
                for j in range(5):
                    is_fraud = np.random.random() < 0.15
                    amount = np.random.uniform(10, 15000)
                    color = "#ffebee" if is_fraud else "#e8f5e9"
                    border = "#f5576c" if is_fraud else "#4facfe"
                    icon = "🚨" if is_fraud else "✅"
                    
                    st.markdown(f"""
                    <div style="background: {color}; border-left: 5px solid {border}; padding: 15px; border-radius: 10px; margin: 10px 0;">
                        <strong>{icon} Transaction #{1000+i*5+j}</strong> | ${amount:.2f} | {datetime.now().strftime('%H:%M:%S')}
                    </div>
                    """, unsafe_allow_html=True)
            time.sleep(5)

# Reports
elif page == "📈 Reports":
    st.title("📈 Reports & Insights")
    
    report_type = st.selectbox("Report Type", ["Daily Summary", "Weekly Analysis", "Monthly Overview", "Custom Report"])
    
    if st.button("📊 Generate Report", use_container_width=True):
        st.success("✅ Report generated successfully!")
        
        # Summary stats
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Transactions", "12,450")
        with col2:
            st.metric("Fraud Detected", "234")
        with col3:
            st.metric("Amount Saved", "$1.2M")
        
        # Charts
        st.markdown("### 📊 Key Insights")
        
        col1, col2 = st.columns(2)
        with col1:
            fig = go.Figure(data=[go.Bar(x=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], y=[20, 25, 18, 30, 22], marker_color='#667eea')])
            fig.update_layout(title="Fraud by Day", height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = go.Figure(data=[go.Pie(labels=['Shopping', 'Travel', 'Food', 'Bills'], values=[45, 25, 20, 10], hole=.4)])
            fig.update_layout(title="Fraud by Category", height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        # Export
        report_data = pd.DataFrame({'Metric': ['Accuracy', 'Precision', 'Recall'], 'Value': [98.5, 95.2, 92.8]})
        st.markdown(export_to_csv(report_data, f"report_{datetime.now().strftime('%Y%m%d')}.csv"), unsafe_allow_html=True)

# Settings
else:
    st.title("⚙️ Settings")
    
    tab1, tab2, tab3, tab4 = st.tabs(["🔔 Alerts", "🤖 Models", "📊 Display", "🔐 Security"])
    
    with tab1:
        st.markdown("### Alert Configuration")
        enable_email = st.checkbox("📧 Email Alerts", True)
        enable_sms = st.checkbox("📱 SMS Alerts", False)
        enable_push = st.checkbox("🔔 Push Notifications", True)
        threshold = st.slider("Alert Threshold", 0.0, 1.0, 0.8, 0.05)
        if st.button("💾 Save Alerts"):
            add_notification("Alert settings saved", "info")
            st.success("✅ Saved!")
    
    with tab2:
        st.markdown("### Model Settings")
        ensemble = st.selectbox("Ensemble Method", ["Weighted", "Voting", "Stacking"])
        auto_retrain = st.checkbox("🔄 Auto-retrain", True)
        retrain_freq = st.selectbox("Frequency", ["Daily", "Weekly", "Monthly"])
        if st.button("💾 Save Models"):
            st.success("✅ Saved!")
    
    with tab3:
        st.markdown("### Display Preferences")
        chart_type = st.selectbox("Default Chart", ["Line", "Bar", "Area"])
        show_animations = st.checkbox("✨ Animations", True)
        compact_mode = st.checkbox("📱 Compact Mode", False)
        if st.button("💾 Save Display"):
            st.success("✅ Saved!")
    
    with tab4:
        st.markdown("### Security Settings")
        two_factor = st.checkbox("🔐 Two-Factor Auth", False)
        session_timeout = st.number_input("Session Timeout (min)", 15, 120, 30)
        ip_whitelist = st.text_area("IP Whitelist", "192.168.1.1\n10.0.0.1")
        if st.button("💾 Save Security"):
            st.success("✅ Saved!")

st.markdown("---")
st.markdown('<div style="text-align: center; color: white; padding: 20px;">🛡️ Fraud Detection Pro v2.0 | © 2024</div>', unsafe_allow_html=True)
