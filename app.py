import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_manager import generate_mock_data, get_optimization_tips, MODEL_PRICING
from datetime import datetime, timedelta

# Page Configuration
st.set_page_config(
    page_title="AI Cost Observability Dashboard",
    page_icon="💸",
    layout="wide",
)

# Custom Styles
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("styles.css")

# --- App Title and Header ---
st.markdown("""
    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 24px;">
        <h1 style="background: linear-gradient(90deg, #6366f1, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 2.5rem;">
            AI Cost Observability Dashboard
        </h1>
        <div style="background: rgba(255, 255, 255, 0.05); padding: 8px 16px; border-radius: 12px; font-weight: 500;">
            🛰 Live Infrastructure Cost Monitoring
        </div>
    </div>
""", unsafe_allow_html=True)

# --- Sidebar Configuration ---
with st.sidebar:
    st.image("https://img.icons8.com/isometric-line/100/null/financial-growth.png", width=80)
    st.header("Settings & Budget")
    
    monthly_budget = st.slider("Monthly Budget ($)", 100, 5000, 1500)
    
    st.divider()
    
    st.subheader("Filters")
    selected_timeframe = st.selectbox("Timeframe", ["Last 7 Days", "Last 30 Days", "Current Month"])
    
    st.subheader("Model Usage Alerts")
    enable_alerts = st.toggle("Enable Budget Alerts", value=True)
    
    st.divider()
    st.caption("v1.0.0 - Built for Day 16 of the 50-Day AI Challenge")

# --- Data Generation ---
@st.cache_data
def load_data():
    return generate_mock_data(800)

df = load_data()

# Date Filtering Logic
if selected_timeframe == "Last 7 Days":
    cutoff_date = datetime.now() - timedelta(days=7)
elif selected_timeframe == "Last 30 Days":
    cutoff_date = datetime.now() - timedelta(days=30)
else:
    cutoff_date = datetime.now().replace(day=1)

filtered_df = df[df['timestamp'] >= cutoff_date]

# --- Overview Metrics ---
total_cost = filtered_df['cost'].sum()
total_tokens = filtered_df['tokens_total'].sum()
avg_cost_per_req = filtered_df['cost'].mean()
budget_usage = (total_cost / monthly_budget) * 100

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.metric("Total Spend", f"${total_cost:.2f}")
with m2:
    st.metric("Total Tokens", f"{total_tokens / 1_000_000:.2f}M")
with m3:
    st.metric("Avg Cost / Request", f"${avg_cost_per_req:.4f}")
with m4:
    st.metric("Budget Usage", f"{budget_usage:.1f}%", delta=f"{budget_usage - 50:.1f}%")

# --- Budget Alert Section ---
st.divider()

if enable_alerts:
    if budget_usage > 90:
        st.warning(f"🚨 CRITICAL: Budget usage is at {budget_usage:.1f}%. Immediate intervention required to avoid overruns.")
    elif budget_usage > 75:
        st.info(f"⚠️ ALERT: You have consumed {budget_usage:.1f}% of your ${monthly_budget} budget.")
    else:
        st.success(f"✅ Healthy: Cost usage is well within your budget boundaries ({budget_usage:.1f}% used).")

# --- Visualizations ---
st.write("")
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("💸 Cost Break-down by Feature")
    feature_cost = filtered_df.groupby('feature')['cost'].sum().reset_index()
    fig1 = px.pie(feature_cost, values='cost', names='feature', hole=0.4, 
                  color_discrete_sequence=px.colors.sequential.Plasma_r)
    fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', 
                       font_color='white', margin=dict(t=30, b=0, l=0, r=0))
    st.plotly_chart(fig1, use_container_width=True)

with col_right:
    st.subheader("🕒 Daily Spending Trend")
    daily_spend = filtered_df.resample('D', on='timestamp')['cost'].sum().reset_index()
    fig2 = px.area(daily_spend, x='timestamp', y='cost', color_discrete_sequence=['#6366f1'])
    fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                       font_color='white', xaxis_title=None, yaxis_title="Cost ($)",
                       margin=dict(t=30, b=0, l=0, r=0))
    st.plotly_chart(fig2, use_container_width=True)

# --- More Visualizations Row 2 ---
col_m1, col_m2 = st.columns(2)

with col_m1:
    st.subheader("🧠 Model Market Share (by Usage)")
    model_usage = filtered_df.groupby('model').size().reset_index(name='count')
    fig3 = px.bar(model_usage, x='model', y='count', color='model', 
                  color_discrete_sequence=px.colors.qualitative.Pastel)
    fig3.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                       font_color='white', xaxis_title=None, yaxis_title="Call Count")
    st.plotly_chart(fig3, use_container_width=True)

with col_m2:
    st.subheader("⚡ Latency vs Cost Correlation")
    fig4 = px.scatter(filtered_df.sample(200), x='latency_ms', y='cost', color='model',
                      size='tokens_total', hover_data=['feature'])
    fig4.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                       font_color='white', xaxis_title="Latency (ms)", yaxis_title="Request Cost ($)")
    st.plotly_chart(fig4, use_container_width=True)

# --- Optimization Suggestions ---
st.divider()
st.subheader("🚀 Cost Optimization Strategies")
tips = get_optimization_tips(filtered_df)

tip_cols = st.columns(len(tips))
for i, tip in enumerate(tips):
    with tip_cols[i]:
        impact_class = f"impact-{tip['impact'].lower()}"
        st.markdown(f"""
            <div class="opt-card">
                <div style="font-weight:700; font-size: 1.1rem; margin-bottom: 8px;">{tip['title']}</div>
                <div style="font-size: 0.9rem; color: rgba(255,255,255,0.7); line-height: 1.5; margin-bottom: 12px;">{tip['description']}</div>
                <span class="{impact_class}">Impact: {tip['impact']}</span>
            </div>
        """, unsafe_allow_html=True)

# --- Recent Activity Log ---
st.divider()
st.subheader("📜 Recent Request Logs")
st.dataframe(
    filtered_df.sort_values('timestamp', ascending=False).head(20)[['timestamp', 'model', 'feature', 'input_tokens', 'output_tokens', 'cost']],
    use_container_width=True
)

st.markdown("""
<div style="text-align: center; margin-top: 50px; padding: 20px; color: rgba(255,255,255,0.4); border-top: 1px solid rgba(255,255,255,0.1);">
    Made with ❤️ by AI Cost Observability Team | 50-Day AI Challenge
</div>
""", unsafe_allow_html=True)
