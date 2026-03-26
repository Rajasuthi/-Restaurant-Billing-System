# 🍛 Annapoorna Restaurant Billing System

A full-stack Restaurant Billing System built with **Python (Flask)** backend and **HTML/CSS/JS** frontend.

---

## 📁 Project Structure

```
restaurant-billing/
│
├── app.py               ← Flask backend (routes, bill logic, CSV storage)
├── menu.json            ← Menu data (20 items: Veg, Non-Veg, Drinks)
├── bills.csv            ← Auto-created; stores all transaction records
├── requirements.txt     ← Python dependencies
│
├── templates/
│   └── index.html       ← Frontend UI (menu, cart, receipt, history)
│
└── static/
    └── style.css        ← Warm South Indian aesthetic styling
```

---

## ⚙️ Setup & Run

### Step 1 – Install Python & Flask

```bash
pip install flask
# or
pip install -r requirements.txt
```

### Step 2 – Run the App

```bash
python app.py
```

### Step 3 – Open in Browser

```
http://127.0.0.1:5000
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 🍽️ Menu Display | 20 South Indian items across Veg / Non-Veg / Drinks |
| 🔍 Category Filter | Filter menu by Veg, Non-Veg, or Drinks |
| 🛒 Cart Management | Add items with quantity selector, update or remove |
| 💰 GST Calculation | Choose 5% (Food) or 18% (Premium) GST |
| 🧾 Receipt Modal | Full itemized bill with Bill ID, date/time, totals |
| 🖨️ Print Bill | Browser print dialog for physical receipts |
| 💾 Save to CSV | Every bill auto-saved to `bills.csv` |
| 📋 History View | View all past transactions in a table |

---

## 🔌 API Endpoints

| Method | Route | Description |
|---|---|---|
| GET | `/` | Serves the main UI |
| GET | `/api/menu` | Returns all menu items as JSON |
| POST | `/api/generate-bill` | Calculates bill, saves to CSV, returns receipt data |
| GET | `/api/bills` | Returns all past bills from CSV |

### POST `/api/generate-bill` – Request Body

```json
{
  "cart": [
    { "id": 1, "qty": 2 },
    { "id": 10, "qty": 1 }
  ],
  "gst_rate": 5,
  "customer_name": "Raj Kumar",
  "table_no": "4"
}
```

---

## 📊 Bill Calculation Logic

```python
subtotal = sum(item.price * item.qty for item in cart)
gst      = subtotal * (gst_rate / 100)   # 5% or 18%
total    = subtotal + gst
```

---

## 🧩 Tech Stack

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Storage**: CSV file (bills.csv)
- **Fonts**: Playfair Display + DM Sans (Google Fonts)
- **Theme**: Warm Terracotta & Saffron

---

## 📌 Notes

- `bills.csv` is auto-created on first bill generation
- Bill IDs are timestamp-based (e.g., `BILL20250325143022`)
- All prices in Indian Rupees (₹)
