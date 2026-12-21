from flask import Flask, send_file, render_template
from openpyxl import load_workbook
import os
import threading
import time
from scraper import narxlarni_yangila, EXCEL_FAYL

YANGILASH_ORALIGI = 1800  # soniya (30 daqiqa)

app = Flask(__name__)


def fonda_yangilash():
    while True:
        try:
            narxlarni_yangila()
        except Exception as xato:
            print("Yangilashda xato:", xato)
        time.sleep(YANGILASH_ORALIGI)


threading.Thread(target=fonda_yangilash, daemon=True).start()


@app.route("/")
def bosh_sahifa():
    # Sayt endi ishga tushgan bo'lsa, birinchi narxlar hali olinmagan bo'lishi mumkin
    if not os.path.exists(EXCEL_FAYL):
        return render_template("index.html", oxirgi=None, tarix=[])
    ws = load_workbook(EXCEL_FAYL).active
    qatorlar = list(ws.values)[1:]  # birinchi qator sarlavha, uni tashlab ketamiz
    tarix = qatorlar[::-1][:10]     # eng yangi 10 ta qator, yangisi tepada
    return render_template("index.html", oxirgi=tarix[0], tarix=tarix)


@app.route("/yuklab-olish")
def yuklab_olish():
    if not os.path.exists(EXCEL_FAYL):
        return "Ma'lumot hali yo'q. Bir daqiqadan keyin qayta urinib ko'ring.", 404
    return send_file(EXCEL_FAYL, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
