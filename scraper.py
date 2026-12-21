from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from datetime import datetime
from openpyxl import Workbook, load_workbook
import os

NARX_SELEKTOR = '[data-test="instrument-price-last"]'
EXCEL_FAYL = "narxlar.xlsx"


def brauzer_och():
    options = webdriver.ChromeOptions()
    # Headless rejim ishlatilmaydi: Investing.com unga 403 qaytaradi. Serverda oddiy Chrome virtual ekranda (Xvfb) ishlaydi
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")  
    options.add_argument("--blink-settings=imagesEnabled=false")
    # Kam xotira uchun (Render bepul tarifi 512 MB): reklama oynalari alohida jarayon ochmasin
    options.add_argument("--disable-features=site-per-process,IsolateOrigins")
    options.add_argument("--renderer-process-limit=1")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--js-flags=--max-old-space-size=256")
    options.add_argument("--window-size=1280,800")
    options.page_load_strategy = "eager"
    if os.path.exists("/usr/bin/chromium"):
        options.binary_location = "/usr/bin/chromium"
        return webdriver.Chrome(options=options, service=Service("/usr/bin/chromedriver"))
    return webdriver.Chrome(options=options)


def narx_ol(driver, url):
    driver.get(url)
    matn = WebDriverWait(driver, 30).until(
        lambda d: d.find_element(By.CSS_SELECTOR, NARX_SELEKTOR).text.strip()
    )
    narx = matn.replace(",", "")
    narx = float(narx)
    return narx


def narxlarni_yangila():
    driver = brauzer_och()
    try:
        alyuminiy = narx_ol(driver, "https://www.investing.com/commodities/aluminum")
        pvx = narx_ol(driver, "https://www.investing.com/commodities/pvc-com-futures")
    finally:
        driver.quit()  # xato bo'lsa ham brauzer yopiladi

    vaqt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Alyuminiy:", alyuminiy, "pvx:", pvx, "Vaqt:", vaqt)

    if os.path.exists(EXCEL_FAYL):
        wb = load_workbook(EXCEL_FAYL)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Vaqt", "Alyuminiy", "PVX"])
    ws.append([vaqt, alyuminiy, pvx])
    wb.save(EXCEL_FAYL)


if __name__ == "__main__":
    narxlarni_yangila()
