from flask import Flask, render_template, request

app = Flask(__name__)

# Valyuta kurslari (So'mdagi qiymati)
VALYUTALAR = {
    "USD": 12500.78,
    "EUR": 13800.87,
    "RUB": 140.50,
    "CNY": 1770.00,
    "KZT": 26.00,
    "TRY": 380.00,
    "AED": 3500.00,
    "GBP": 16500.00,
    "JPY": 82.00,
    "CHF": 14600.00
}

@app.route("/", methods=["GET", "POST"])
def index():
    natija = None
    xatolik = None
    kiritilgan_summa = ""
    tanlangan_valyuta = "USD"

    if request.method == "POST":
        try:
            summa = float(request.form.get("summa"))
            valyuta = request.form.get("valyuta")
            
            kiritilgan_summa = summa
            tanlangan_valyuta = valyuta

            if valyuta in VALYUTALAR:
                # 1% komissiya/chegirma chegirib tashlanadi (sizning kodingizdagi kabi)
                sof_summa = summa - (summa / 100)
                kurs = VALYUTALAR[valyuta]
                hisoblangan_qiymat = round(sof_summa / kurs, 3)
                
                natija = {
                    "sof_summa": round(sof_summa, 2),
                    "qiymat": hisoblangan_qiymat,
                    "valyuta": valyuta
                }
            else:
                xatolik = "Tanlangan valyuta kursi topilmadi!"
        except (ValueError, TypeError):
            xatolik = "Iltimos, to'g'ri son kiriting!"

    return render_template(
        "index.html", 
        valyutalar=VALYUTALAR.keys(), 
        natija=natija, 
        xatolik=xatolik,
        summa=kiritilgan_summa,
        tanlangan_valyuta=tanlangan_valyuta
    )

if __name__ == "__main__":
    app.run(debug=True)