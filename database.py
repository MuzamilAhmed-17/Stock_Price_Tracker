import mysql.connector
import time
from data_fetcher import fetch_data

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="stock_price_tracker"
)

while True:
    symbol, current_price, volume, day_high, day_low, market_cap = fetch_data()

    cursor = connection.cursor()

    query = "INSERT INTO price_history (symbol, currentPrice, volume, dayHigh, dayLow, marketCap) VALUES (%s, %s, %s, %s, %s, %s)"

    cursor.execute(query, (symbol, current_price, volume, day_high, day_low, market_cap))

    connection.commit()

    print(f"Data Saved! Price: {current_price}")

    cursor.close()

    time.sleep(10)