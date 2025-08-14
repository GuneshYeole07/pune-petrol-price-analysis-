
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

def main():
    df = pd.read_csv("data/petrol_prices_pune.csv")
    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df = df.sort_values("Date")
    series = pd.Series(df["Price"].values, index=pd.DatetimeIndex(df["Date"])).asfreq("D").interpolate()
    model = ARIMA(series, order=(2,1,2))
    fit = model.fit()
    steps = 30
    fc = fit.forecast(steps=steps)
    out = pd.DataFrame({"Date": fc.index, "Forecast": np.round(fc.values, 2)})
    out.to_csv("data/forecast_30d.csv", index=False)
    print("Saved 30‑day forecast to data/forecast_30d.csv")

    # Plot and save
    fig, ax = plt.subplots(figsize=(10,4))
    ax.plot(series.index, series.values, label="History")
    ax.plot(out["Date"], out["Forecast"], label="Forecast")
    ax.set_title("Pune Petrol Price – 30‑Day Forecast (ARIMA)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price (₹/L)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("data/forecast_plot.png", dpi=160)
    print("Saved plot to data/forecast_plot.png")

if __name__ == "__main__":
    main()
