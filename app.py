import streamlit as st
import pandas as pd
from fetch_data import get_bitcoin_price
from datetime import datetime
import os
from streamlit_autorefresh import st_autorefresh
from anomaly_detector import detect_anomaly

FILE_PATH = "data/data.csv"

st.set_page_config(page_title="Real-Time Dashboard", layout="wide")

# AUTO REFRESH every 5 seconds
st_autorefresh(interval=15000, key="refresh")


def save_data(price):

    if os.path.exists(FILE_PATH):
        df = pd.read_csv(FILE_PATH)
    else:
        df = pd.DataFrame(columns=["timestamp", "price"])

    new_row = pd.DataFrame([{
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "price": float(price)
    }])

    df = pd.concat([df, new_row], ignore_index=True)

    df.to_csv(FILE_PATH, index=False)

    return df

st.title("📊 Real-Time Bitcoin Dashboard")

price = get_bitcoin_price()

if price is None:
    st.error("⚠️ API error or rate limit. Try again in a few seconds.")
    st.stop()

df = pd.read_csv(FILE_PATH)

# avoid duplicate entries (DO NOT STOP APP)
if len(df) == 0 or float(df.iloc[-1]["price"]) != float(price):
    df = save_data(price)