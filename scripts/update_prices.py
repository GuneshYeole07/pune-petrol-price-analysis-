
import argparse
import os
from datetime import datetime
import pandas as pd

# Stub for adding today's price. Replace with scraper logic later.
def append_today_price(csv_path: str, price: float):
    today = datetime.today().strftime("%Y-%m-%d")
    if not os.path.exists(csv_path):
        df = pd.DataFrame(columns=["Date", "Price"])
        df.to_csv(csv_path, index=False)
    df = pd.read_csv(csv_path)
    if (df["Date"] == today).any():
        print(f"Price for {today} already exists. Skipping.")
        return
    df = pd.concat([df, pd.DataFrame({"Date":[today], "Price":[round(price,2)]})], ignore_index=True)
    df.to_csv(csv_path, index=False)
    print(f"Saved price for {today}: ₹{price}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Append today's petrol price to CSV.")
    parser.add_argument("--price", type=float, required=True, help="Today's petrol price in ₹/L (e.g., 112.35)")
    parser.add_argument("--csv", type=str, default="data/petrol_prices_pune.csv", help="Path to CSV file")
    args = parser.parse_args()
    append_today_price(args.csv, args.price)
