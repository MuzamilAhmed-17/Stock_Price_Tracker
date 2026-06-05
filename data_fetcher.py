import yfinance as yf

def fetch_data():
    aapl = yf.Ticker("AAPL")
    symbol = aapl.info["symbol"]
    current_price = aapl.info['currentPrice']
    volume = aapl.info['volume']
    day_high = aapl.info['dayHigh']
    day_low = aapl.info['dayLow']
    market_cap = aapl.info['marketCap']
    return symbol, current_price, volume, day_high, day_low, market_cap