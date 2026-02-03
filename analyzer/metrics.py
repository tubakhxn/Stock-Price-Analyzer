import pandas as pd
import numpy as np

def calculate_metrics(df: pd.DataFrame) -> dict:
    metrics = {}
    df['Daily Return'] = df['Adj Close'].pct_change()
    metrics['daily_returns'] = df['Daily Return']
    metrics['cumulative_returns'] = (1 + df['Daily Return']).cumprod() - 1
    metrics['volatility'] = df['Daily Return'].std() * np.sqrt(252)
    metrics['sma_20'] = df['Adj Close'].rolling(window=20).mean()
    metrics['sma_50'] = df['Adj Close'].rolling(window=50).mean()
    metrics['sma_200'] = df['Adj Close'].rolling(window=200).mean()
    return metrics
