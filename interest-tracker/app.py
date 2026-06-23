from flask import Flask, render_template, request
import json

app = Flask(__name__)

def calculate_si(principal, rate, time):
    si = (principal * rate * time) / 100
    amount = principal + si
    return si, amount

def calculate_ci(principal, rate, time):
    amount = principal * ((1 + rate/100) ** time)
    ci = amount - principal
    return ci, amount

def save_history(data):
    try:
        with open("history.json", "r") as f:
            old_data = json.load(f)
    except:
        old_data = []

    old_data.append(data)

    with open("history.json", "w") as f:
        json.dump(old_data, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        P = float(request.form["principal"])
        R = float(request.form["rate"])
        T = float(request.form["time"])

        si, si_amount = calculate_si(P, R, T)
        ci, ci_amount = calculate_ci(P, R, T)

        data = {
            "principal": P,
            "rate": R,
            "time": T,
            "simple_interest": si,
            "si_amount": si_amount,
            "compound_interest": ci,
            "ci_amount": ci_amount
        }

        save_history(data)

        return render_template("index.html",
                               si=si,
                               si_amount=si_amount,
                               ci=ci,
                               ci_amount=ci_amount)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
