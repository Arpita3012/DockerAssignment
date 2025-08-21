import os
import requests
import psycopg2
from psycopg2.extras import execute_values

API_KEY = os.getenv("API_KEY")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_NAME = os.getenv("POSTGRES_DB")
DB_HOST = "postgres"

def fetch_stock_data(symbol="AAPL"):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if "Time Series (Daily)" not in data:
            raise ValueError("Invalid response or rate limit exceeded")
        return data["Time Series (Daily)"]
    except Exception as e:
        print(f"❌ Error fetching data: {e}")
        return {}

def store_data(stock_data, symbol="AAPL"):
    if not stock_data:
        print("⚠️ No data to insert")
        return

    conn = psycopg2.connect(
        dbname=DB_NAME, user=DB_USER, password=DB_PASS, host=DB_HOST
    )
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stock_prices (
            id SERIAL PRIMARY KEY,
            symbol TEXT,
            date DATE,
            open FLOAT,
            high FLOAT,
            low FLOAT,
            close FLOAT,
            volume BIGINT
        );
    """)

    records = [
        (
            symbol,
            date,
            float(values["1. open"]),
            float(values["2. high"]),
            float(values["3. low"]),
            float(values["4. close"]),
            int(values["5. volume"])
        )
        for date, values in stock_data.items()
    ]

    try:
        execute_values(cur,
            "INSERT INTO stock_prices (symbol, date, open, high, low, close, volume) VALUES %s ON CONFLICT DO NOTHING",
            records
        )
        conn.commit()
        print(f"✅ Inserted {len(records)} records for {symbol}")
    except Exception as e:
        print(f"❌ Database insert error: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()

def run(symbol="AAPL"):
    stock_data = fetch_stock_data(symbol)
    store_data(stock_data, symbol)

if __name__ == "__main__":
    run()
