# Price Tracker: Aluminium and PVC

A single web page that tracks the daily prices of two materials from Investing.com:

- [Aluminium](https://www.investing.com/commodities/aluminum) (USD)
- [Polyvinyl Chloride Futures, DPVc1](https://www.investing.com/commodities/pvc-com-futures) (CNY)

**Live demo:** _add the Render link here_

## Features

- Parses both pages with Selenium and Chrome. Investing.com returns 403 to headless Chrome, so on the server Chrome runs in a normal window on a virtual display (Xvfb).
- Shows the current price of each material and the last fetch time.
- Updates the prices automatically every 30 minutes in a background thread.
- Keeps a price history and offers it as an Excel file with the **Excel yuklab olish** ("Download as Excel") button.

## How it works

```
scraper.py  ->  narxlar.xlsx  ->  app.py  ->  browser
 (fetches)      (history)        (shows, serves the file)
```

| File | Purpose |
|---|---|
| `scraper.py` | Opens each page, waits for the price element `[data-test="instrument-price-last"]`, reads the price and appends a row to `narxlar.xlsx` |
| `app.py` | Flask app: the main page `/`, the Excel download `/yuklab-olish` and the background update thread |
| `templates/index.html` | The page layout |
| `Dockerfile` | Installs Python, Chromium and the app for deployment |

## Run locally

Requires Python 3.12+ and Google Chrome.

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The first prices appear about a minute after start.

## Deploy (Render)

1. New -> Web Service -> connect this repository.
2. Render detects the `Dockerfile`, so no build or start commands are needed.
3. Deploy, then open the service URL.

## Notes

- **PVC data:** Investing.com marks the PVC page as "Closed" and shows historical data, so its price may not change between fetches. The app records exactly what the page shows.
- **Storage:** on Render's free plan the disk is temporary, so the history resets when the service restarts or redeploys. The free service also sleeps after 15 minutes without visits and fetches new prices when it wakes up.
