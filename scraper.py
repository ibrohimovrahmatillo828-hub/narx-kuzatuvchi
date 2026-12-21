from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from datetime import datetime
from openpyxl import Workbook, load_workbook
import os

NARX_SELEKTOR = '[data-test="instrument-price-last"]'
EXCEL_FAYL = "narxlar.xlsx"


def brauzer_och():
    options = webdriver.ChromeOptions()
    # Headless rejim ishlatilmaydi: Investing.com unga 403 qaytaradi. GitHub Actions'da Chrome virtual ekranda (xvfb-run) ishlaydi
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--blink-settings=imagesEnabled=false")
    options.page_load_strategy = "eager"
    return webdriver.Chrome(options=options)


def narx_ol(driver, url):
    driver.get(url)
    try:
        matn = WebDriverWait(driver, 30).until(
            lambda d: d.find_element(By.CSS_SELECTOR, NARX_SELEKTOR).text.strip()
        )
    except TimeoutException:
        # Sahifa nima ko'rsatganini xabarga qo'shamiz: masalan, sayt bloklagan bo'lsa
        sahifa = driver.find_element(By.TAG_NAME, "body").text[:200]
        raise TimeoutException(f"{url} da narx topilmadi. Sarlavha: {driver.title!r}. Sahifa: {sahifa!r}")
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
