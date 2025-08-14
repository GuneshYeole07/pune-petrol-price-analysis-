
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from io import BytesIO

st.set_page_config(page_title="Pune Petrol Price Analysis", page_icon="⛽", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/petrol_prices_pune.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")
    return df

def plot_series(df, with_roll=False, window=7):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df["Date"], df["Price"], label="Daily Price")
    if with_roll and len(df) >= window:
        ax.plot(df["Date"], df["Price"].rolling(window).mean(), label=f"{window}-Day Rolling Avg")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price (₹/L)")
    ax.set_title("Pune Petrol Price")
    ax.grid(True, alpha=0.3)
    ax.legend()
    return fig

def arima_forecast(df, horizon=30):
    # ARIMA needs a univariate series
    series = df.set_index("Date")["Price"].asfreq("D").interpolate()
    # Simple order choice; you can tune p,d,q
    model = ARIMA(series, order=(2,1,2))
    fitted = model.fit()
    fc = fitted.forecast(steps=horizon)
    fc = fc.rename("Forecast")
    out = pd.DataFrame({"Date": fc.index, "Forecast": np.round(fc.values, 2)})
    return out

st.title("⛽ Pune Petrol Price Analysis & Forecast")
st.caption("Interactive dashboard with rolling averages and ARIMA-based 30‑day forecast.")

df = load_data()

with st.sidebar:
    st.header("Controls")
    with_roll = st.checkbox("Show rolling average", value=True)
    window = st.slider("Rolling window (days)", 3, 30, 7)
    horizon = st.slider("Forecast horizon (days)", 7, 60, 30)

st.subheader("Historical Trend")
fig_hist = plot_series(df, with_roll=with_roll, window=window)
st.pyplot(fig_hist)

st.subheader("30‑Day Forecast")
forecast_df = arima_forecast(df, horizon=horizon)
st.dataframe(forecast_df, use_container_width=True)

fig_fc, ax = plt.subplots(figsize=(10,4))
ax.plot(df["Date"], df["Price"], label="History")
ax.plot(forecast_df["Date"], forecast_df["Forecast"], label="Forecast")
ax.set_title("ARIMA Forecast")
ax.set_xlabel("Date")
ax.set_ylabel("Price (₹/L)")
ax.grid(True, alpha=0.3)
ax.legend()
st.pyplot(fig_fc)

st.download_button(
    "Download forecast as CSV",
    data=forecast_df.to_csv(index=False).encode("utf-8"),
    file_name="pune_petrol_forecast.csv",
    mime="text/csv"
)

st.markdown("---")
st.caption("Tip: Replace the sample dataset with your real daily scrape and this app updates automatically.")
