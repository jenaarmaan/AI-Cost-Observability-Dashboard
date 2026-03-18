---
title: AI Cost Observability Dashboard
emoji: 💸
colorFrom: indigo
colorTo: purple
sdk: streamlit
sdk_version: 1.35.0
app_file: app.py
pinned: false
---

# 💸 AI Cost Observability Dashboard

Build for Day 16 of the **50-Day AI Challenge**.

## 🔴 Pain Point
AI usage cost becomes visible only after spending occurs. Teams deploy AI features without real-time cost observability, leading to budget overruns and inefficient system design.

## 🧠 Core Features
- **Simulated token usage tracker**: Real-time tracking of input and output tokens across multiple models (GPT-4, Claude 3.5, Llama 3).
- **Cost per request visualization**: Understand the financial impact of every single LLM call.
- **Cost-per-feature breakdown**: Analyze which features (Chat, Search, Summarization) are driving the most spend.
- **Budget threshold alerts**: Automatic visual warnings when spending exceeds predefined limits.
- **Optimization suggestions**: AI-driven tips to reduce costs (e.g., model switching, RAG vs Full context).

## 🚀 Technical Stack
- **Framework**: Streamlit
- **Visualization**: Plotly
- **Data Engine**: Pandas & Numpy (Simulated)
- **Styling**: Custom CSS with Glassmorphism and Outfit Typography

## 🛠 Setup locally
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`
