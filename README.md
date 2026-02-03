# Stock Price Analyzer

Author: tubakhxn

## Project Description
Stock Price Analyzer is a Python tool to fetch, analyze, and visualize historical stock price data. It calculates key metrics and generates informative graphs for any stock ticker using Yahoo Finance.

## Features
- Fetch historical stock price data using yfinance
- User input for ticker, start date, end date
- Calculate daily returns, cumulative returns, volatility, and moving averages (20, 50, 200)
- Generate and save graphs as PNG files:
  - Stock price with moving averages
  - Daily returns
  - Cumulative returns

## Setup Instructions
1. Clone or fork this repository.
2. Open a terminal in the project directory.
3. Run the following command to set up the environment and install dependencies:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

## How to Run
1. Activate the virtual environment:
   ```
   venv\Scripts\activate
   ```
2. Run the program:
   ```
   python main.py
   ```
3. Follow the prompts to enter stock ticker and date range.

## Example Output
- PNG files saved in the project directory:
  - AAPL_price_sma.png
  - AAPL_daily_returns.png
  - AAPL_cumulative_returns.png

## Contributing
- Fork the repository
- Create a new branch for your feature or bugfix
- Submit a pull request with a clear description

## License
MIT
