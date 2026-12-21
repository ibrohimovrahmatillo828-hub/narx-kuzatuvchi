from flask import Flask, render_template, send_file
from openpyxl import load_workbook
from io import BytesIO
from urllib.request import urlopen

# Narxlarni GitHub Actions oladi va narxlar.xlsx ni repozitoriyga saqlaydi. Sayt shu faylni o'qiydi
EXCEL_URL = "https://raw.githubusercontent.com/ibrohimovrahmatillo828-hub/narx-kuzatuvchi/main/narxlar.xlsx"

app = Flask(__name__)


def excel_yukla():
    try:
        with urlopen(EXCEL_URL, timeout=15) as javob:
            return javob.read()
    except OSError as xato:
        print("Excel'ni olib bo'lmadi:", xato)
        return None


@app.route("/")
def bosh_sahifa():
    fayl = excel_yukla()
    if fayl is None:
        return render_template("index.html", oxirgi=None, tarix=[])
    ws = load_workbook(BytesIO(fayl)).active
    qatorlar = list(ws.values)[1:]  # birinchi qator sarlavha, uni tashlab ketamiz
    if not qatorlar:
        return render_template("index.html", oxirgi=None, tarix=[])
    tarix = qatorlar[::-1][:10]     # eng yangi 10 ta qator, yangisi tepada
    return render_template("index.html", oxirgi=tarix[0], tarix=tarix)


@app.route("/yuklab-olish")
def yuklab_olish():
    fayl = excel_yukla()
    if fayl is None:
        return "Ma'lumot hali yo'q. Birozdan keyin qayta urinib ko'ring.", 404
    return send_file(BytesIO(fayl), as_attachment=True, download_name="narxlar.xlsx")


if __name__ == "__main__":
    app.run(debug=True)
