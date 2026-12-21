# Price Tracker: Aluminium and PVC

A single web page that tracks the daily prices of two materials from Investing.com:

- [Aluminium](https://www.investing.com/commodities/aluminum) (USD)
- [Polyvinyl Chloride Futures, DPVc1](https://www.investing.com/commodities/pvc-com-futures) (CNY)

**Live demo:** https://narx-kuzatuvchi.onrender.com

## Features

- Parses both pages with Selenium and Chrome.
- A scheduled job (Windows Task Scheduler) fetches new prices every 30 minutes and keeps the full history in `narxlar.xlsx`.
- The web page shows the current price of each material, the last fetch time and the 10 latest records.
- **Excel yuklab olish** ("Download as Excel") button downloads the whole history.

## How it works

```
Task Scheduler, every 30 min                     Render (web page)
  yangilash.ps1: scraper.py -> narxlar.xlsx -> GitHub -> app.py -> browser
```

| File | Purpose |
|---|---|
| `scraper.py` | Opens each page, waits for the price element `[data-test="instrument-price-last"]`, reads the price and appends a row to `narxlar.xlsx` |
| `yangilash.ps1` | Runs `scraper.py` and pushes the updated `narxlar.xlsx` to this repository. Task Scheduler starts it every 30 minutes |
| `app.py` | Flask app: the main page `/` and the Excel download `/yuklab-olish`. Reads `narxlar.xlsx` from this repository |
| `templates/index.html` | The page layout |
| `Dockerfile` | Runs the Flask app with gunicorn on Render |

### Why the scraper runs on a local computer

- Investing.com is protected by Cloudflare. It returns 403 to headless Chrome and shows a bot check ("Just a moment...") to cloud servers such as GitHub Actions runners, so the scraper runs a normal Chrome window from a regular connection.
- Chrome needs more than the 512 MB of memory that Render's free plan offers, so the web server only shows the data.

The trade-off: prices are updated while the computer is on. The page always shows when the latest prices were fetched.

## Run locally

Requires Python 3.12+ and Google Chrome.

```bash
pip install -r requirements.txt
python scraper.py   # fetch prices into narxlar.xlsx
python app.py       # web page at http://127.0.0.1:5000
```

The web page shows the data from this GitHub repository.

### Schedule the updates (Windows)

```powershell
$a = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$PWD\yangilash.ps1`""
$t = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 30)
Register-ScheduledTask -TaskName "Narx kuzatuvchi" -Action $a -Trigger $t
```

## Deploy (Render)

1. New -> Web Service -> Public Git Repository -> this repository.
2. Render detects the `Dockerfile`, so no build or start commands are needed.
3. Choose the Free instance type and deploy.

## Notes

- **PVC data:** Investing.com marks the PVC page as "Closed" and shows historical data, so its price may not change between fetches. The app records exactly what the page shows.
- **Free plan:** the Render service sleeps after 15 minutes without visits, so the first visit can take about a minute.
