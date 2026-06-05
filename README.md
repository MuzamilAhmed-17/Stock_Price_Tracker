# 📈 Stock Price Tracker

Real-time stock price tracker that fetches AAPL data using yfinance, stores it in MySQL, predicts future prices with Linear Regression (R² = 0.9995), and visualizes everything on an interactive Streamlit dashboard.

---

## 🚀 Features

- **Real-Time Data Fetching** — Fetches live AAPL stock prices every 10 seconds using `yfinance`
- **MySQL Storage** — Automatically stores all fetched data into a structured MySQL database
- **ML Price Prediction** — Linear Regression model trained on historical data with R² = 0.9995
- **Interactive Dashboard** — Streamlit + Plotly dashboard with auto-refresh and a dedicated Prediction tab
- **Agile Development** — Built across 4 structured sprints using Agile methodology

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3 |
| Data Fetching | yfinance |
| Database | MySQL |
| Machine Learning | Scikit-learn (Linear Regression) |
| Dashboard | Streamlit, Plotly |
| IDE | PyCharm |

---

## 📁 Project Structure

```
Stock_Price_Tracker/
│
├── data_fetcher.py        # Fetches real-time stock data using yfinance
├── db_handler.py          # MySQL connection and data storage logic
├── model.py               # Linear Regression ML model training & prediction
├── dashboard.py           # Streamlit + Plotly interactive dashboard
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MuzamilAhmed-17/Stock_Price_Tracker.git
cd Stock_Price_Tracker
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MySQL Database

Create a database in MySQL and update your credentials in `db_handler.py`:

```python
host="localhost",
user="root",
password="Muzamil2k",
database="stock_price_tracker"
```

### 4. Run the Dashboard

```bash
streamlit run dashboard.py
```

---

## 📊 ML Model Performance

| Metric | Value |
|---|---|
| Algorithm | Linear Regression |
| R² Score | 0.9995 |
| Stock | AAPL (Apple Inc.) |
| Data Interval | 10-second real-time intervals |

---

## 🗂️ Development Sprints (Agile)

| Sprint | Goal | Status |
|---|---|---|
| Sprint 1 | Data fetching with yfinance (AAPL) | ✅ Done |
| Sprint 2 | MySQL database integration | ✅ Done |
| Sprint 3 | Linear Regression ML model | ✅ Done |
| Sprint 4 | Streamlit + Plotly dashboard with auto-refresh | ✅ Done |



## 👤 Author

**Muzamil Ahmed**
- 📧 GitHub: [@MuzamilAhmed-17](https://github.com/MuzamilAhmed-17)
- 🎓 Software Engineering — Mehran University of Engineering & Technology

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
