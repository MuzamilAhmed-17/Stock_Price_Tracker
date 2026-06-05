import streamlit as st
import pandas as pd
import mysql.connector
from streamlit_autorefresh import st_autorefresh
import plotly.express as px
import joblib

st_autorefresh(interval=10000, key = "refresh")

st.title('Stock Price Tracker')
st.subheader('AAPL - Apple Inc.')

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="stock_price_tracker"
)

df = pd.read_sql("SELECT * FROM price_history ORDER BY timestamp ASC", connection)

latest = df.tail(1).iloc[0]
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📋 Data", "🔮 Prediction"])

with tab1:
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Current Price", latest['currentPrice'])

    with col2:
        st.metric("Day High", latest['dayHigh'])

    with col3:
        st.metric("Day Low", latest['dayLow'])

    with col4:
        st.metric("Volume", latest['volume'])

    fig = px.line(df, x = "timestamp", y = "currentPrice", title = "AAPL Price History", color_discrete_sequence=["#00FF7F"])
    fig.update_layout(
        xaxis_title = "Time",
        yaxis_title = "Price",
    )
    st.plotly_chart(fig)

with tab2:
    st.write(df.tail(10))

with tab3:
    model = joblib.load('stock_price_tracker_model.pkl')

    prev_price = df['currentPrice'].iloc[-1]
    moving_average = df['currentPrice'].tail(5).mean()

    predicted = model.predict([[prev_price, moving_average]])
    predicted_price = predicted[0][0]

    difference = predicted_price - prev_price

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Current Price", f"${prev_price:.2f}")
    with col2:
        st.metric("Predicted Price", f"${predicted_price:.2f}")
    with col3:
        st.metric("Difference", f"${difference:.2f}", delta=f"{difference:.2f}")

    # taking 50 rows
    df_tail = df.tail(50).copy()

    # making predictions from model for the rows
    df_tail["prev_price"] = df_tail["currentPrice"].shift(1)
    df_tail["moving_avg"] = df_tail["currentPrice"].rolling(5).mean()
    df_tail = df_tail.dropna()

    df_tail["predicted"] = model.predict(df_tail[["prev_price", "moving_avg"]])

    # For chart
    fig2 = px.line(df_tail, x="timestamp", y=["currentPrice", "predicted"],
                   title="Actual vs Predicted Price",
                   color_discrete_sequence=["#00FF7F", "#FF6B6B"])

    fig2.update_layout(xaxis_title="Time", yaxis_title="Price (USD)")
    st.plotly_chart(fig2)


