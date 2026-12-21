# Price Tracker: Aluminium and PVC

A single web page that tracks the daily prices of two materials from Investing.com:

- [Aluminium](https://www.investing.com/commodities/aluminum) (USD)
- [Polyvinyl Chloride Futures, DPVc1](https://www.investing.com/commodities/pvc-com-futures) (CNY)

**Live demo:** https://narx-kuzatuvchi.onrender.com

## Features

- Parses both pages with Selenium and Chrome.
- A cron job (GitHub Actions) fetches new prices every 30 minutes and keeps the full history in `narxlar.xlsx`.
- The web page shows the current price of each material, the last fetch time and the 10 latest records.
- **Excel yuklab olish** ("Download as Excel") button downloads the whole history.

## How it works

```
GitHub Actions (cron, every 30 min)        Render (web page)
  scraper.py -> narxlar.xlsx -> repo  ->  app.py reads narxlar.xlsx -> browser
```

| File | Purpose |
|---|---|
| `scraper.py` | Opens each page, waits for the price element `[data-test="instrument-price-last"]`, reads the price and appends a row to `narxlar.xlsx` |
| `.github/workflows/narxlar.yml` | Cron job: runs `scraper.py` and commits the updated `narxlar.xlsx` |
| `app.py` | Flask app: the main page `/` and the Excel download `/yuklab-olish`. Reads `narxlar.xlsx` from this repository |
| `templates/index.html` | The page layout |
| `Dockerfile` | Runs the Flask app with gunicorn on Render |

Why the scraper does not run on the web server: Investing.com is a heavy page, and Chrome needs more than the 512 MB of memory that Render's free plan offers. GitHub Actions runners have enough memory and Chrome preinstalled. Investing.com also returns 403 to headless Chrome, so the scraper runs a normal Chrome window on a virtual display (`xvfb-run`).

## Run locally

Requires Python 3.12+ and Google Chrome.

```bash
pip install -r requirements.txt
python scraper.py   # fetch prices into narxlar.xlsx
python app.py       # web page at http://127.0.0.1:5000
```

The local web page shows the data from this GitHub repository.

## Deploy (Render)

1. New -> Web Service -> Public Git Repository -> this repository.
2. Render detects the `Dockerfile`, so no build or start commands are needed.
3. Choose the Free instance type and deploy.

## Notes

- **PVC data:** Investing.com marks the PVC page as "Closed" and shows historical data, so its price may not change between fetches. The app records exactly what the page shows.
- **Schedule:** GitHub may start scheduled jobs a few minutes late. The job can also be started by hand from the Actions tab (Run workflow).
- **Free plan:** the Render service sleeps after 15 minutes without visits, so the first visit can take about a minute. Price collection does not depend on it.
