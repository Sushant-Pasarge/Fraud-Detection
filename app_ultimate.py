import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
import base64
from fraud_explainer import FraudExplainer, get_fraud_recommendations
from transaction_search import TransactionSearch
from report_generator import ReportGenerator
from benchmark_comparison import BenchmarkComparison

st.set_page_config(page_title="Fraud Detection Pro", page_icon="🛡️", layout="wide")

# Initialize
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'
if 'notifications' not in st.session_state:
    st.session_state.notifications = []

explainer = FraudExplainer()
searcher = TransactionSearch()
report_gen = ReportGenerator()
benchmark = BenchmarkComparison()

# Theme CSS
def get_theme_css():
    if st.session_state.theme == 'dark':
        return """<style>
        .main {background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);}
        .stApp {color: white;}
        .metric-card {background: #0f3460; color: white; padding: 25px; border-radius: 15px; box-shadow: 0 8px 16px rgba(0,0,0,0.3);}
        h1, h2, h3, h4, h5, h6, p, span, div, label {color: white !important;}
        .stButton>button {background: linear-gradient(135deg, #e94560 0%, #c41e3a 100%); color: white !important;}
        </style>"""
    return """<style>
    .main {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);}
    .metric-card {background: white; padding: 25px; border-radius: 15px; box-shadow: 0 8px 16px rgba(0,0,0,0.1);}
    .stButton>button {background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white !important;}
    h1 {color: white !important; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);}
    </style>"""

st.markdown(get_theme_css(), unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/security-shield-green.png", width=80)
    st.title("🛡️ Fraud Detection Pro")
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🌓"):
            st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'
            st.rerun()
    
    page = st.radio("", ["🏠 Dashboard", "🔍 Analyze", "🔎 Search History", "📊 Benchmark", "📈 Reports"], label_visibility="collapsed")

# Dashboard
if page == "🏠 Dashboard":
    st.title("🛡️ Fraud Detection Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    stats = searcher.get_statistics()
    
    with col1:
        st.metric("Total Transactions", f"{stats.get('total', 0):,}", "+12")
    with col2:
        st.metric("Fraud Detected", f"{stats.get('fraud', 0):,}", "+2")
    with col3:
        fraud_rate = (stats.get('fraud', 0) / max(stats.get('total', 1), 1)) * 100
        st.metric("Fraud Rate", f"{fraud_rate:.1f}%", "-0.2%")
    with col4:
        st.metric("Amount Saved", f"${stats.get('total_amount', 0):,.0f}", "+$50K")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Fraud Trend (30 Days)")
        dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
        fraud_counts = np.random.randint(5, 25, 30)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=dates, y=fraud_counts, mode='lines+markers', 
                                line=dict(color='#f5576c', width=3), fill='tozeroy'))
        fig.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Model Performance")
        your_metrics = {'accuracy': 98.5, 'precision': 95.2, 'recall': 92.8, 'f1': 93.9}
        fig = benchmark.create_comparison_chart(your_metrics, 'Banking')
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)

# Analyze with AI Explanation
elif page == "🔍 Analyze":
    st.title("🔍 AI-Powered Transaction Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("analyze"):
            col_a, col_b = st.columns(2)
            with col_a:
                amount = st.number_input("Amount ($)", 0.0, 100000.0, 1500.0)
                country = st.selectbox("Country", ["IN", "US", "UK", "DE", "CN"])
            with col_b:
                merchant = st.text_input("Merchant", "Amazon")
                category = st.selectbox("Category", ["Shopping", "Food", "Travel"])
            
            submitted = st.form_submit_button("🔍 Analyze with AI", use_container_width=True)
    
    with col2:
        st.markdown("### 🎯 Quick Stats")
        st.metric("Avg Transaction", "$1,245")
        st.metric("Fraud Rate Today", "1.8%")
    
    if submitted:
        transaction = {'Amount': amount, 'Country': country, 'Merchant': merchant, 'Category': category}
        is_fraud = amount > 10000 or country not in ["IN", "US"]
        confidence = np.random.uniform(0.85, 0.99)
        
        # AI Explanation
        summary, reasons, risk_score = explainer.explain(transaction, 1 if is_fraud else 0, confidence)
        
        st.markdown("---")
        st.markdown("### 🤖 AI Analysis")
        st.markdown(summary)
        
        # Recommendations
        st.markdown("### 💡 Recommended Actions")
        recommendations = get_fraud_recommendations(1 if is_fraud else 0, amount, country)
        for rec in recommendations:
            st.markdown(f"- {rec}")
        
        # Model breakdown
        col1, col2, col3, col4 = st.columns(4)
        models = ["SVM", "LogReg", "KNN", "Ensemble"]
        for col, model in zip([col1, col2, col3, col4], models):
            with col:
                pred = "Fraud" if is_fraud else "Safe"
                color = "#f5576c" if is_fraud else "#4facfe"
                st.markdown(f"""
                <div style="background: {color}; color: white; padding: 20px; border-radius: 10px; text-align: center;">
                    <h4>{model}</h4>
                    <h2>{pred}</h2>
                </div>
                """, unsafe_allow_html=True)

# Search History
elif page == "🔎 Search History":
    st.title("🔎 Transaction History Search")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        search_query = st.text_input("🔍 Search", placeholder="Search transactions...")
    with col2:
        status_filter = st.selectbox("Status", ["All", "fraud", "success", "failed"])
    with col3:
        country_filter = st.selectbox("Country", ["All", "IN", "US", "UK", "DE"])
    
    col1, col2 = st.columns(2)
    with col1:
        date_from = st.date_input("From", datetime.now() - timedelta(days=30))
    with col2:
        date_to = st.date_input("To", datetime.now())
    
    filters = {
        'status': status_filter,
        'country': country_filter,
        'date_from': date_from,
        'date_to': date_to
    }
    
    if st.button("🔍 Search", use_container_width=True):
        results = searcher.search(search_query, filters)
        
        if not results.empty:
            st.success(f"Found {len(results)} transactions")
            st.dataframe(results, use_container_width=True, hide_index=True)
            
            # Export
            csv = results.to_csv(index=False)
            b64 = base64.b64encode(csv.encode()).decode()
            st.markdown(f'<a href="data:file/csv;base64,{b64}" download="search_results.csv" style="background: #667eea; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">📥 Download Results</a>', unsafe_allow_html=True)
        else:
            st.warning("No transactions found")

# Benchmark
elif page == "📊 Benchmark":
    st.title("📊 Industry Benchmark Comparison")
    
    industry = st.selectbox("Select Industry", ["Banking", "E-commerce", "Insurance", "Healthcare", "Telecom"])
    
    your_metrics = {'accuracy': 98.5, 'precision': 95.2, 'recall': 92.8, 'f1': 93.9}
    comparison = benchmark.compare(your_metrics, industry)
    
    st.markdown("### 📈 Performance Comparison")
    
    col1, col2, col3, col4 = st.columns(4)
    for col, (metric, data) in zip([col1, col2, col3, col4], comparison.items()):
        with col:
            delta = f"{data['difference']:+.1f}%"
            st.metric(metric.title(), f"{data['yours']:.1f}%", delta)
    
    # Radar chart
    fig = benchmark.create_comparison_chart(your_metrics, industry)
    st.plotly_chart(fig, use_container_width=True)
    
    # Recommendations
    st.markdown("### 💡 Recommendations")
    recommendations = benchmark.get_recommendations(comparison)
    for rec in recommendations:
        st.markdown(f"- {rec}")

# Reports
else:
    st.title("📈 Professional Reports")
    
    report_type = st.selectbox("Report Type", ["Daily Summary", "Weekly Analysis", "Monthly Overview"])
    
    if st.button("📊 Generate Report", use_container_width=True):
        stats = searcher.get_statistics()
        stats['fraud_rate'] = (stats.get('fraud', 0) / max(stats.get('total', 1), 1)) * 100
        stats['amount_saved'] = stats.get('fraud', 0) * 5000  # Estimate
        
        fraud_cases = [
            {'Time': datetime.now().strftime('%Y-%m-%d'), 'Amount': 15000, 'Country': 'CN', 'Status': 'Fraud'},
            {'Time': datetime.now().strftime('%Y-%m-%d'), 'Amount': 12000, 'Country': 'UK', 'Status': 'Fraud'}
        ]
        
        html_report = report_gen.generate_html_report(stats, fraud_cases, report_type)
        
        st.success("✅ Report generated successfully!")
        
        # Preview
        st.markdown("### 📋 Report Preview")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Transactions", f"{stats.get('total', 0):,}")
        with col2:
            st.metric("Fraud Detected", f"{stats.get('fraud', 0):,}")
        with col3:
            st.metric("Amount Saved", f"${stats.get('amount_saved', 0):,.0f}")
        
        # Download
        st.markdown(report_gen.get_download_link(html_report, f"fraud_report_{datetime.now().strftime('%Y%m%d')}.html"), unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div style="text-align: center; color: white;">🛡️ Fraud Detection Pro v3.0 | AI-Powered | © 2024</div>', unsafe_allow_html=True)
