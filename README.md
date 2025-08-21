# 📈 Dockerized Stock Market Data Pipeline

This project implements a **Dockerized data pipeline** using **Apache Airflow** to fetch stock market data from Alpha Vantage and store it into **PostgreSQL**.

## 🚀 Features
- Automated data fetching via Airflow DAG
- JSON parsing & transformation
- PostgreSQL storage
- Error handling & retries
- Environment variable-based secrets management
- Fully Dockerized with `docker-compose`

## 🛠️ Setup Instructions

1. Clone this repo:
   ```bash
   git clone https://github.com/your-username/stock_pipeline.git
   cd stock_pipeline
   ```

2. Copy environment variables:
   ```bash
   cp .env.example .env
   ```
   Fill in your Alpha Vantage API key.

3. Build & run containers:
   ```bash
   docker-compose up --build
   ```

4. Open Airflow UI:
   ```
   http://localhost:8080
   ```
   Enable the DAG `stock_market_pipeline`.

5. Connect to PostgreSQL:
   ```bash
   docker exec -it stock_pipeline-postgres-1 psql -U airflow -d stocks
   ```

   Check stored data:
   ```sql
   SELECT * FROM stock_prices LIMIT 5;
   ```

## 📌 Notes
- Airflow scheduler runs the DAG **daily**.
- Update symbol in `stock_dag.py` or make it dynamic with Airflow Variables.
- If API rate limits are hit, retry will automatically trigger.
