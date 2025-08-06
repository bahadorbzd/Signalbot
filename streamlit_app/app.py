import streamlit as st
import requests
import pandas as pd
from streamlit_autorefresh import st_autorefresh

BASE_URL = "http://api:8000"

st.title("📋 KuCoin Price")

@st.cache_data(ttl=60)
def get_markets():
    try:
        response = requests.get(f"{BASE_URL}/markets/")
        response.raise_for_status()
        return response.json().get("markets", [])
    except requests.RequestException:
        return []

@st.cache_data(ttl=60)
def get_candles(market):
    try:
        response = requests.get(f"{BASE_URL}/candles/", params={"market": market})
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return {}

def process_data(data_list, label):
    df = pd.DataFrame(data_list)
    if df.empty:
        return df
    df["datetime"] = pd.to_datetime(df["timestamp"], unit="s", utc=True)
    df["datetime"] = df["datetime"].dt.strftime("%Y/%m/%d %H:%M")
    df["type"] = label
    return df[["datetime", "price", "type"]]

markets = get_markets()

if not markets:
    st.error("❌ Couldn't fetch markets. Please try again later.")
else:
    selected_market = st.selectbox("Select Market", markets)
    if selected_market:
        data = get_candles(selected_market)
        if not data:
            st.error("❌ Couldn't fetch candle data. Please try again later.")
        else:
            exist_data = data.get("exist", [])
            prediction_data = data.get("prediction", [])
            df_exist = process_data(exist_data, "Real")
            df_prediction = process_data(prediction_data, "Prediction")
            if df_exist.empty and df_prediction.empty:
                st.warning("⚠️ No data available for this market.")
            else:
                df = pd.concat([df_exist, df_prediction], ignore_index=True)
                df = df.sort_values("datetime", ascending=False).reset_index(drop=True)
                st.subheader(f"📅 Price Chart for {selected_market}")
                st.dataframe(df, use_container_width=True, height=None)

st_autorefresh(interval=60 * 1000, key="auto_refresh")
