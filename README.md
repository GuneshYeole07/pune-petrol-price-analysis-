
# Pune Petrol Price Analysis & Forecast 🚗💹

A human-friendly Streamlit app and scripts to analyze daily **petrol prices in Pune** and generate a **30‑day forecast**.  
This starter repo ships with a realistic sample dataset so you can run everything immediately, and it’s structured to plug in a real scraper later.

## Features
- Clean dataset (`data/petrol_prices_pune.csv`) with ~180 days of daily prices
- Trend charts with rolling averages
- 30-day forecast using ARIMA (statsmodels)
- Streamlit app for interactive exploration
- Extensible scraper stub to add real prices

## Project Structure
```
pune-petrol-price-analysis/
├── app.py                     # Streamlit UI
├── data/
│   └── petrol_prices_pune.csv # Daily prices (sample)
├── notebooks/
│   └── analysis_starter.ipynb # Starter notebook
├── scripts/
│   ├── update_prices.py       # Append today's price (manual/API-ready)
│   └── forecast_prices.py     # Train ARIMA, save forecast + plot
├── requirements.txt
├── LICENSE
└── README.md
```

## Quickstart
```bash
# 1) Create a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the Streamlit app
streamlit run app.py
```

The app will open in your browser. Use the sidebar to toggle rolling average and forecast horizon.

## CLI Usage (Scripts)
Generate a fresh 30‑day forecast and a PNG plot:
```bash
python scripts/forecast_prices.py
```
Append today's price (manual entry for now; replace with scraper later):
```bash
python scripts/update_prices.py --price 112.35
```

## Add Real Scraping (Optional)
- Replace the stub in `update_prices.py` with requests/BeautifulSoup calls to a reliable source (e.g., OMC pages).
- Ensure you respect robots.txt and site terms, or use an official API if available.

## Notes
- The included dataset is a realistic synthetic series for demonstration.
- ARIMA is used for its lighter install footprint vs. heavy Prophet builds.
- Keep your repo unique: add **diesel**, **monthly % change**, or **crude correlation** extensions.

## License
MIT
