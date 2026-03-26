from flask import Flask, render_template, request, jsonify
import json
import csv
import os
from datetime import datetime

app = Flask(__name__)

# Always resolve files relative to this script's directory
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
MENU_FILE  = os.path.join(BASE_DIR, "menu.json")
BILLS_FILE = os.path.join(BASE_DIR, "bills.csv")

def load_menu():
    with open(MENU_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def ensure_bills_csv():
    if not os.path.exists(BILLS_FILE):
        with open(BILLS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["bill_id", "date_time", "items", "subtotal", "gst_rate", "gst_amount", "total", "customer_name", "table_no"])

def generate_bill_id():
    now = datetime.now()
    return f"BILL{now.strftime('%Y%m%d%H%M%S')}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/menu")
def get_menu():
    return jsonify(load_menu())

@app.route("/api/generate-bill", methods=["POST"])
def generate_bill():
    data = request.json
    cart = data.get("cart", [])
    gst_rate = float(data.get("gst_rate", 5)) / 100
    customer_name = data.get("customer_name", "Guest")
    table_no = data.get("table_no", "1")

    menu = load_menu()
    menu_map = {item["id"]: item for item in menu}

    items_detail = []
    subtotal = 0
    for entry in cart:
        item_id = entry["id"]
        qty = entry["qty"]
        item = menu_map.get(item_id)
        if item:
            line_total = item["price"] * qty
            subtotal += line_total
            items_detail.append({
                "name": item["name"],
                "price": item["price"],
                "qty": qty,
                "total": line_total,
                "category": item["category"],
                "emoji": item["emoji"]
            })

    gst_amount = round(subtotal * gst_rate, 2)
    final_total = round(subtotal + gst_amount, 2)
    bill_id = generate_bill_id()
    date_time = datetime.now().strftime("%d %b %Y, %I:%M %p")

    # Save to CSV
    ensure_bills_csv()
    with open(BILLS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        items_str = "; ".join([f"{i['name']} x{i['qty']} = ₹{i['total']}" for i in items_detail])
        writer.writerow([bill_id, date_time, items_str, subtotal, int(gst_rate * 100), gst_amount, final_total, customer_name, table_no])

    return jsonify({
        "bill_id": bill_id,
        "date_time": date_time,
        "customer_name": customer_name,
        "table_no": table_no,
        "items": items_detail,
        "subtotal": subtotal,
        "gst_rate": int(gst_rate * 100),
        "gst_amount": gst_amount,
        "final_total": final_total
    })

@app.route("/api/bills")
def get_bills():
    ensure_bills_csv()
    bills = []
    try:
        with open(BILLS_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                bills.append(row)
    except Exception:
        pass
    return jsonify(list(reversed(bills)))

if __name__ == "__main__":
    ensure_bills_csv()
    app.run(debug=True)
