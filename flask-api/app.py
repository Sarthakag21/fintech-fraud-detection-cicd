from flask import Flask, render_template
from producer import save_transaction
from datetime import datetime
import random

app = Flask(__name__)

cities = ["Delhi", "Mumbai", "Bangalore", "Pune", "Chennai", "Hyderabad", "Jaipur", "Chandigarh", "Kolkata", "Patna"]
payment_modes = ["UPI", "Credit Card", "Debit Card", "Wallet"]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/submit")
def submit_transaction():

    txn = {
        "transaction_id": "TXN" + str(random.randint(100000, 999999)),
        "user_id": "USER" + str(random.randint(1, 100000)),
        "merchant_id": "MER" + str(random.randint(1, 10000)),
        "amount": random.randint(500, 100000),
        "transaction_city": random.choice(cities),
        "payment_mode": random.choice(payment_modes),
        "transaction_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    save_transaction(txn)
    return render_template("result.html", txn=txn)


if __name__ == "__main__":
    app.run(debug=True)