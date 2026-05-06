# ✈️ Intelligent Flight Price Alert System

A Python automation project that monitors flight prices from Delhi to global destinations, logs price history, and sends personalized HTML email alerts to multiple users when cheap deals are found.

Built as a capstone inspired by Angela Yu's 100 Days of Python Bootcamp (Days 39–40) — extended with multi-user support, price history logging, and a user signup system.

---

## 🏗️ Project Structure

```
flight_finder/
├── main.py                  # 🚀 Orchestrator — run this
├── data_manager.py          # 📊 Reads/writes Google Sheets via Sheety
├── flight_search.py         # 🔍 Searches flights via SerpApi (Google Flights)
├── notification_manager.py  # 📧 Sends HTML email alerts + welcome emails
├── signup.py                # 👥 Add new users interactively
├── .env                     # 🔑 API keys (never commit this!)
├── requirements.txt         # 📦 Dependencies
└── README.md
```

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| SerpApi (Google Flights) | Live flight price data |
| Sheety | Google Sheets as a REST API database |
| smtplib + Gmail | HTML email alerts |
| python-dotenv | Secure config management |

---

## 🗂️ Google Sheets Structure

One Google Sheet with **3 tabs:**

### `prices` — destination cities + your budget thresholds
| city | iataCode | lowestPrice |
|------|----------|-------------|
| Tokyo | TYO | 80000 |
| Paris | CDG | 70000 |
| London | LHR | 65000 |
| Bangkok | BKK | 35000 |
| Dubai | DXB | 25000 |
| Singapore | SIN | 40000 |
| New York | JFK | 90000 |
| Bali | DPS | 45000 |

### `users` — people subscribed to alerts
| name | email | cities |
|------|-------|--------|
| Tanmay | you@gmail.com | Tokyo,Paris,London |
| Friend | friend@gmail.com | Bangkok,Dubai |

> Use `all` in cities column to subscribe to every destination.

### `priceHistory` — auto-filled by the app every run
| city | iataCode | price | date | outDate | returnDate | airline |
|------|----------|-------|------|---------|------------|---------|

---

## 🔑 Environment Variables (`.env`)

```env
SERPAPI_KEY=your_serpapi_key
SHEETY_PRICES_URL=https://api.sheety.co/xxx/flightPrices/prices
SHEETY_USERS_URL=https://api.sheety.co/xxx/flightPrices/users
SHEETY_HISTORY_URL=https://api.sheety.co/xxx/flightPrices/priceHistory
SMTP_EMAIL=your_gmail@gmail.com
SMTP_PASSWORD=your_16char_app_password
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
ORIGIN_CITY=Delhi
ORIGIN_IATA=DEL
```

---

## 🚀 Setup & Run

### 1. Install dependencies
```powershell
pip install -r requirements.txt
```

### 2. Fill in your `.env` file with credentials

### 3. Run the alert system
```powershell
python main.py
```

### 4. Add a new user
```powershell
python signup.py
```
Prompts for name, email, and cities → adds to Google Sheet + sends welcome email.

---

## 🔄 How It Works

1. **Fetches** destination cities + price thresholds from `prices` sheet
2. **Fetches** all subscribed users from `users` sheet
3. **Searches** cheapest round-trip flights from Delhi for the next 3 months via SerpApi
4. **Logs** every price found to `priceHistory` sheet with timestamp
5. **Compares** found price against threshold
6. **Alerts** only the users who subscribed to that city — personalized HTML email

---

## 📧 Email Features

- **Deal alert** — beautiful HTML email with price, airline, dates, savings vs threshold, and link to Google Flights
- **Welcome email** — sent automatically when a new user signs up via `signup.py`
- **Personalized** — each user only gets alerts for their chosen cities

---

## 📌 Resume Line
> Engineered an automated flight price monitoring system integrating SerpApi Google Flights, Google Sheets (Sheety), and Gmail SMTP with multi-user support, price history logging, and real-time personalized deal alerts from Delhi to global destinations.