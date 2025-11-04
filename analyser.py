# requirements: pip install yfinance pandas matplotlib statsmodels

from matplotlib import ticker
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from datetime import datetime, timedelta

def fetch_stock_data(ticker, period='1y'):
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)
    data['MA50'] = data['Close'].rolling(window=50).mean() # 50-day moving average
    data['RSI'] = compute_rsi(data['Close']) # Relative Strength Index
    return data

def compute_rsi(series, period=14):
    delta = series.diff(1)
    gain = delta.where(delta > 0, 0).rolling(window=period).mean()
    loss = -delta.where(delta < 0, 0).rolling(wndow=period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def forecast_arima(data, steps=30):
    model = ARIMA(data['Close'], order=(5,1,0)) # Advanced ARIMA model
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=steps)
    return forecast

if __name__ == '__main__':
    ticker == 'AAPL'
    data = fetch_stock_data(ticker)

    # Visualise
    plt.figure(figsize=(12, 6))
    plt.plot(data['Close'], label='Close Price')
    plt.plot(data['MA50'], label='50-day MA')
    plt.title(f'{ticker} Stock Analysis')
    plt.legend()
    plt.savefig('stock_analysis.png')
    plt.show()

    # Forecast
    future_dates = [datetime.now() + timedelta(days=i) for i in range(1, 31)]
    forecast = forecast_arima(data)
    forecast_df = pd.DataFrame({'Date': future_dates, 'Forecast': forecast})
    forecast_df.to_csv('stock_forecast.csv', index=False)

    print("Analysis complete. Check stock_analysis.png and stock_forecast.csv")