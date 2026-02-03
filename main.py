# Stock Price Analyzer
# Author: tubakhxn

from analyzer.data_fetcher import fetch_stock_data
from analyzer.metrics import calculate_metrics
from analyzer.plots import plot_stock_data

import sys

def main():
    print("Welcome to Stock Price Analyzer!")
    ticker = input("Enter stock ticker (e.g. AAPL): ").strip().upper()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    try:
        df = fetch_stock_data(ticker, start_date, end_date)
    except Exception as e:
        print(f"Error fetching data: {e}")
        sys.exit(1)

    metrics = calculate_metrics(df)
    plot_stock_data(df, metrics, ticker)
    print("Analysis complete. Plots saved as PNG files.")

if __name__ == "__main__":
    main()
