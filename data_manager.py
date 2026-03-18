import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Pricing per 1M tokens in USD ($)
MODEL_PRICING = {
    "GPT-4o": {"input": 5.00, "output": 15.00},
    "GPT-4o-mini": {"input": 0.15, "output": 0.60},
    "Claude-3-5-Sonnet": {"input": 3.00, "output": 15.00},
    "Claude-3-Haiku": {"input": 0.25, "output": 1.25},
    "Llama-3-70B": {"input": 0.80, "output": 0.80},
    "Llama-3-8B": {"input": 0.10, "output": 0.10},
}

FEATURES = [
    "Customer Support Chat",
    "Doc Summarization",
    "Smart Search",
    "Code Assistant",
    "Content Generation",
    "Internal Analytics"
]

def generate_mock_data(num_requests=500):
    """
    Generates a list of simulated AI requests.
    """
    data = []
    end_time = datetime.now()
    start_time = end_time - timedelta(days=30)
    
    for _ in range(num_requests):
        # Weighted random selection of models
        model = random.choices(
            list(MODEL_PRICING.keys()), 
            weights=[20, 30, 15, 20, 10, 5], 
            k=1
        )[0]
        
        feature = random.choice(FEATURES)
        
        # Random input/output tokens based on common tasks
        if feature == "Doc Summarization":
            input_tokens = random.randint(1000, 8000)
            output_tokens = random.randint(100, 500)
        elif feature == "Code Assistant":
            input_tokens = random.randint(500, 4000)
            output_tokens = random.randint(200, 1500)
        else:
            input_tokens = random.randint(50, 500)
            output_tokens = random.randint(20, 300)
            
        # Timestamp
        seconds_ago = random.randint(0, int((end_time - start_time).total_seconds()))
        timestamp = end_time - timedelta(seconds=seconds_ago)
        
        # Cost calculation
        pricing = MODEL_PRICING[model]
        cost = (input_tokens / 1_000_000 * pricing["input"]) + \
               (output_tokens / 1_000_000 * pricing["output"])
        
        # Latency (simulated in ms)
        latency = random.randint(200, 5000)
        
        data.append({
            "timestamp": timestamp,
            "model": model,
            "feature": feature,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": cost,
            "latency_ms": latency,
            "tokens_total": input_tokens + output_tokens
        })
        
    df = pd.DataFrame(data)
    return df.sort_values("timestamp")

def get_optimization_tips(df):
    """
    Suggests optimizations based on usage.
    """
    tips = []
    
    # Check for GPT-4o usage in simple tasks
    gpt4_high_usage = df[df['model'] == 'GPT-4o'].shape[0]
    if gpt4_high_usage > 0:
        gpt4_cost = df[df['model'] == 'GPT-4o']['cost'].sum()
        potential_savings = gpt4_cost * 0.9  # Roughly gpt-4o vs gpt-4o-mini
        tips.append({
            "title": "Expensive Model Detected",
            "description": f"GPT-4o accounts for {gpt4_high_usage} requests. Consider switching simple tasks to GPT-4o-mini to save up to ${potential_savings:.2f}.",
            "impact": "High"
        })
        
    # Check for high token usage in summarization
    summary_avg_tokens = df[df['feature'] == 'Doc Summarization']['input_tokens'].mean()
    if summary_avg_tokens > 5000:
        tips.append({
            "title": "Large Context Payloads",
            "description": "Doc Summarization uses high average input tokens. Implement RAG or dynamic chunking to reduce token costs by ~40%.",
            "impact": "Medium"
        })
        
    # Standard tips
    tips.append({
        "title": "Implement Caching",
        "description": "Cache repeated queries in Smart Search to eliminate redundant model calls and latency.",
        "impact": "Medium"
    })
    
    return tips
