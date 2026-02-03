import matplotlib.pyplot as plt
import pandas as pd

def plot_stock_data(df: pd.DataFrame, metrics: dict, ticker: str):
    # Price with SMAs
    plt.figure(figsize=(12,6))
    plt.plot(df.index, df['Adj Close'], label=f'{ticker} Adj Close')
    plt.plot(df.index, metrics['sma_20'], label='SMA 20')
    plt.plot(df.index, metrics['sma_50'], label='SMA 50')
    plt.plot(df.index, metrics['sma_200'], label='SMA 200')
    plt.title(f'{ticker} Price & Moving Averages')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'{ticker}_price_sma.png')
    plt.close()

    # Daily returns
    plt.figure(figsize=(12,6))
    plt.plot(df.index, metrics['daily_returns'], label='Daily Returns')
    plt.title(f'{ticker} Daily Returns')
    plt.xlabel('Date')
    plt.ylabel('Daily Return')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'{ticker}_daily_returns.png')
    plt.close()

    # Cumulative returns
    plt.figure(figsize=(12,6))
    plt.plot(df.index, metrics['cumulative_returns'], label='Cumulative Returns')
    plt.title(f'{ticker} Cumulative Returns')
    plt.xlabel('Date')
    plt.ylabel('Cumulative Return')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'{ticker}_cumulative_returns.png')
    plt.close()
